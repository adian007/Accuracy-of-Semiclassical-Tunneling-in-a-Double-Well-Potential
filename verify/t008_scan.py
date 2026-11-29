"""Recompute scan gaps blindly in an HO basis, then compare saved artifacts."""

import argparse
import hashlib
import json
import platform
from datetime import UTC, datetime
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import pairwise
from pathlib import Path

import mpmath as mp
import numpy as np

if __package__:
    from .ho_basis_mp import eigenpair
else:
    from ho_basis_mp import eigenpair


TOLERANCE = "1e-6"
THRESHOLD = Decimal("0.05")
REFINEMENTS = ((96, "1.25", 65), (144, "1.25", 65), (144, "1.75", 65), (144, "1.75", 85))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def save(path, record):
    path.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def recompute(action):
    history = []
    for size, frequency, digits in REFINEMENTS:
        with mp.workdps(digits):
            g = mp.mpf(action.denominator) / (6 * action.numerator)
            even, even_residual = eigenpair(size, 0, g, mp.mpf(frequency))
            odd, odd_residual = eigenpair(size, 1, g, mp.mpf(frequency))
            history.append({
                "basis_size_per_parity": size,
                "basis_frequency": frequency,
                "working_decimal_digits": digits,
                "even_energy": mp.nstr(even, 55),
                "odd_energy": mp.nstr(odd, 55),
                "splitting": mp.nstr(odd - even, 55),
                "even_full_residual_norm": mp.nstr(even_residual, 12),
                "odd_full_residual_norm": mp.nstr(odd_residual, 12),
            })
    with localcontext() as context:
        context.prec = 60
        final = history[-1]
        gap = Decimal(final["splitting"])
        if gap <= 0:
            raise ValueError(f"Nonpositive HO gap at S0={action}")
        relative_steps = [
            abs(Decimal(new["splitting"]) - Decimal(old["splitting"])) / gap
            for old, new in pairwise(history)
        ]
        residual_to_gap = (
            Decimal(final["even_full_residual_norm"])
            + Decimal(final["odd_full_residual_norm"])
        ) / gap
        metric = max(*relative_steps, residual_to_gap)
    return {
        "S0_exact": str(action),
        "splitting": str(gap),
        "status": "converged" if metric <= Decimal(TOLERANCE) else "unconverged",
        "relative_refinement_steps": [str(value) for value in relative_steps],
        "total_full_residual_to_gap": str(residual_to_gap),
        "history": history,
    }


def solve(args):
    coordinate_bytes = args.coordinates.read_bytes()
    coordinates = json.loads(coordinate_bytes)
    actions = [Fraction(value) for value in coordinates["coordinates"]]
    if not actions or actions[0] <= 0 or actions != sorted(set(actions)):
        raise ValueError("Expected sorted, distinct, positive action coordinates")
    required = {Fraction(value) for value in coordinates["required"]}
    if not required.issubset(actions) or len(required) < 10:
        raise ValueError("Required verification coordinates must be represented")
    save(args.output, {
        "metadata": {
            "git_commit": None,
            "git_commit_note": "Verification generated before runner commit.",
            "timestamp_utc": datetime.now(UTC).isoformat(),
            "python": platform.python_version(),
            "numpy": np.__version__,
            "mpmath": mp.__version__,
            "params": {"relative_tolerance": TOLERANCE, "refinements": REFINEMENTS},
            "method": "Parity harmonic-oscillator Rayleigh–Ritz with mpmath inverse iteration",
        },
        "coordinates_sha256": digest(coordinate_bytes),
        "required": [str(action) for action in sorted(required)],
        "points": [recompute(action) for action in actions],
    })


def check_thresholds(scan, independent):
    """Check the sampled error classifications after substituting the HO gap."""
    checks = {}
    with localcontext() as context:
        context.prec = 60
        for method in scan["thresholds"]:
            mismatches = []
            checked = 0
            nearest = None
            for point in scan["points"]:
                coordinate = point["S0_exact"]
                approx = point["approximations"][method]
                ho = independent[coordinate]
                if approx["status"] != "ok" or ho["status"] != "converged":
                    continue
                nominal = abs(Decimal(str(approx["relative_error"]))) < THRESHOLD
                error = Decimal(approx["gap"]) / Decimal(ho["splitting"]) - 1
                independent_within = abs(error) < THRESHOLD
                if independent_within != nominal:
                    mismatches.append(coordinate)
                margin = abs(abs(error) - THRESHOLD)
                if nearest is None or margin < nearest[1]:
                    nearest = (coordinate, margin)
                checked += 1
            checks[method] = {
                "checked": checked,
                "classification_mismatches": mismatches,
                "closest_to_threshold": (
                    {"S0_exact": nearest[0], "absolute_margin": str(nearest[1])}
                    if nearest is not None else None
                ),
            }
    return checks


def compare(args):
    blind_bytes = args.blind.read_bytes()
    scan_bytes = args.scan.read_bytes()
    blind = json.loads(blind_bytes)
    scan = json.loads(scan_bytes)
    independent = {row["S0_exact"]: row for row in blind["points"]}
    references = {row["S0_exact"]: row["reference"] for row in scan["points"]}
    if independent.keys() != references.keys():
        raise ValueError("Scan and blind artifact cover different coordinates")
    required = set(blind["required"])
    threshold_bracket_points = {
        coordinate
        for thresholds in scan["thresholds"].values()
        for key in ("first_crossing", "persistent")
        for coordinate in thresholds[key].get("bracket_exact", []) or []
        if coordinate is not None
    }
    domain_boundary = Fraction(8, 3)
    actions = sorted(map(Fraction, references))
    necessary = {
        *threshold_bracket_points,
        str(actions[0]),
        str(actions[-1]),
        str(min(actions, key=lambda action: abs(action - domain_boundary))),
    }
    if not necessary.issubset(required):
        raise ValueError("Required verification list omits an endpoint or threshold witness")
    comparisons = []
    with localcontext() as context:
        context.prec = 60
        for action in actions:
            coordinate = str(action)
            ho = independent[coordinate]
            dvr = references[coordinate]
            relative_error = None
            if dvr["status"] == "converged":
                relative_error = (
                    abs(Decimal(dvr["gap"]) - Decimal(ho["splitting"]))
                    / Decimal(ho["splitting"])
                )
            status = "agreement"
            if ho["status"] != "converged" or relative_error is None:
                status = "unconverged"
            elif relative_error > Decimal(TOLERANCE):
                status = "disagreement"
            comparisons.append({
                "S0_exact": coordinate,
                "S0": float(action),
                "required": coordinate in required,
                "ho_gap": ho["splitting"],
                "dvr_gap": dvr["gap"],
                "ho_status": ho["status"],
                "dvr_status": dvr["status"],
                "relative_difference": str(relative_error) if relative_error is not None else None,
                "status": status,
            })
    comparable = [row for row in comparisons if row["relative_difference"] is not None]
    largest = max(comparable, key=lambda row: Decimal(row["relative_difference"]), default=None)
    save(args.output, {
        "method": "Absolute gap difference divided by the independent HO-basis gap",
        "blind_sha256": digest(blind_bytes),
        "scan_sha256": digest(scan_bytes),
        "tolerance": TOLERANCE,
        "counts": {
            status: sum(row["status"] == status for row in comparisons)
            for status in ("agreement", "disagreement", "unconverged")
        },
        "largest_relative_difference": largest,
        "threshold_classification_checks": check_thresholds(scan, independent),
        "points": comparisons,
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    blind = subparsers.add_parser("solve")
    blind.add_argument("--coordinates", required=True, type=Path)
    blind.add_argument("--output", required=True, type=Path)
    blind.set_defaults(run=solve)
    comparison = subparsers.add_parser("compare")
    comparison.add_argument("--scan", required=True, type=Path)
    comparison.add_argument("--blind", required=True, type=Path)
    comparison.add_argument("--output", required=True, type=Path)
    comparison.set_defaults(run=compare)
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
