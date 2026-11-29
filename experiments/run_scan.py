"""Scan semiclassical splitting errors against refined parity sinc-DVR gaps."""

import argparse
import hashlib
import json
import math
import platform
import subprocess
import tomllib
from datetime import UTC, datetime
from fractions import Fraction
from pathlib import Path

import flint
import mpmath as mp
import numpy as np

from dwt.potentials import zj_double_well
from dwt.precision import mp_lowest_pair
from dwt.semiclassical import delta_garg_closed, delta_garg_wkb, delta_instanton, delta_ll
from dwt.solvers.sinc_dvr import _parity_pair

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "experiments" / "configs" / "scan_S0.toml"
OUTPUT = ROOT / "results" / "processed" / "scan_S0.json"
WKB_BOUNDARY = Fraction(8, 3)
FORMULAS = ("ll", "garg_wkb", "garg_closed", "instanton_1", "instanton_2", "instanton_3")


def load_config():
    return tomllib.loads(CONFIG.read_text(encoding="utf-8"))


def _mp_fraction(value):
    return mp.mpf(value.numerator) / value.denominator


def _string(value):
    return mp.nstr(value, 38)


def evaluate_approximations(s0, reference_gap):
    """Evaluate the six formulas with explicit WKB domain and reference status."""
    s0 = Fraction(s0)
    with mp.workdps(55):
        g = _mp_fraction(1 / (6 * s0))
        reference = None if reference_gap is None else mp.mpf(reference_gap)
        evaluations = {
            "garg_closed": delta_garg_closed(g),
            **{f"instanton_{loops}": delta_instanton(g, loops) for loops in (1, 2, 3)},
        }
        if s0 >= WKB_BOUNDARY:
            evaluations.update(ll=delta_ll(g), garg_wkb=delta_garg_wkb(g))
        approximations = {}
        for name in FORMULAS:
            if name not in evaluations:
                approximations[name] = dict(
                    status="out_of_domain", gap=None, relative_error=None,
                    reason="Fixed energy E=1/2 is above the barrier V0=3*S0/16.",
                )
            else:
                gap = evaluations[name]
                approximations[name] = dict(
                    status="no_converged_reference" if reference is None else "ok",
                    gap=_string(gap),
                    relative_error=None if reference is None else float(gap / reference - 1),
                )
        return approximations


def _refinement_plan(s0, config):
    coarse, fine = (Fraction(config[f"grid_spacing_{level}"]) for level in ("coarse", "fine"))
    coarse_per_block, fine_per_block = (coarse / fine).denominator, (coarse / fine).numerator
    block_width = coarse * coarse_per_block
    a = math.sqrt(6 * float(s0)) / 2
    blocks = math.ceil((a + config["min_tail"]) / block_width)
    half_width = blocks * block_width
    n_fine = blocks * fine_per_block
    extra = math.ceil(Fraction(config["box_extension"]) / fine)
    return [
        ("baseline", half_width, blocks * coarse_per_block),
        ("grid", half_width, n_fine),
        ("box", half_width + extra * fine, n_fine + extra),
    ]


def compute_point(s0, params):
    """Compute and record the reference and approximations for an exact action."""
    s0 = Fraction(s0)
    g_exact = 1 / (6 * s0)
    config = params["reference"]
    tolerance = params["reference_rtol"]
    history = []
    plan = _refinement_plan(s0, config)
    with mp.workdps(65):
        g = _mp_fraction(g_exact)

        def assess(method, label, half_width, n, even, odd, gap, dps=None):
            previous = history[-1] if history and history[-1]["method"] == method else None
            # Retain nonphysical estimates for diagnosis and fail their refinement.
            relative_change = (
                float(abs(mp.mpf(previous["gap"]) / gap - 1))
                if previous is not None and gap > 0 and mp.mpf(previous["gap"]) > 0 else None
            )
            history.append(dict(
                method=method, refinement=label, L=float(half_width), n=n, dps=dps,
                E_even=_string(even), E_odd=_string(odd), gap=_string(gap),
                relative_change=relative_change,
            ))

        if s0 <= config["float64_max_S0"]:
            potential = zj_double_well(float(g))
            for label, half_width, n in plan:
                even, odd, gap, _ = _parity_pair(potential, float(half_width), n)
                assess("float64_cross_parity", label, half_width, n, even, odd, gap)
            gap = mp.mpf(history[-1]["gap"])
            resolution = (
                float(np.finfo(float).eps * max(abs(even), abs(odd)) / gap)
                if gap > 0 else None
            )
            history[-1]["roundoff_indicator"] = resolution
            checks = [history[-2]["relative_change"], history[-1]["relative_change"], resolution]
        else:
            checks = []
        if not checks or any(change is None or change > tolerance for change in checks):
            for label, half_width, n in plan:
                dps = config["flint_dps"]
                even, odd = mp_lowest_pair(g, L=_mp_fraction(half_width), n=n, dps=dps)
                assess("flint", label, half_width, n, even, odd, odd - even, dps)
            _, half_width, n = plan[-1]
            dps = config["flint_refined_dps"]
            even, odd = mp_lowest_pair(g, L=_mp_fraction(half_width), n=n, dps=dps)
            assess("flint", "precision", half_width, n, even, odd, odd - even, dps)
            checks = [row["relative_change"] for row in history[-3:]]

        converged = all(change is not None and change <= tolerance for change in checks)
        gap = history[-1]["gap"] if converged else None
        return dict(
            S0=float(s0), S0_exact=str(s0), g=_string(g), barrier_height=float(3 * s0 / 16),
            reference=dict(
                status="converged" if converged else "unconverged", gap=gap,
                method=history[-1]["method"],
                relative_uncertainty=max(checks) if converged else None,
                history=history,
            ),
            approximations=evaluate_approximations(s0, gap),
        )


def _classification(row, name, target):
    approximation = row["approximations"][name]
    if approximation["status"] != "ok":
        return approximation["status"]
    error = approximation["relative_error"]
    uncertainty = row["reference"]["relative_uncertainty"]
    lower = (1 + error) / (1 + uncertainty) - 1
    upper = (1 + error) / (1 - uncertainty) - 1
    if -target < lower and upper < target:
        return "within"
    if lower >= target or upper <= -target:
        return "outside"
    return "threshold_uncertain"


def _classified_points(points, name, target):
    return [(Fraction(row["S0_exact"]), _classification(row, name, target)) for row in points]


def _crossings(classified):
    previous = None
    for action, state in classified:
        if state not in {"within", "outside"}:
            continue
        if previous is not None and previous[1] != state:
            yield previous[0], action, state
        previous = action, state


def _bracket(status, left=None, right=None):
    has_right = right is not None
    return dict(
        status=status,
        bracket=[None if left is None else float(left), float(right)] if has_right else None,
        bracket_exact=[None if left is None else str(left), str(right)] if has_right else None,
        barrier_bracket=(
            [None if left is None else float(3 * left / 16), float(3 * right / 16)]
            if has_right else None
        ),
    )


def summarize_thresholds(points, params):
    thresholds = {}
    target = params["threshold_error"]
    for name in FORMULAS:
        classified = _classified_points(points, name, target)
        in_domain = [(s0, status) for s0, status in classified if status != "out_of_domain"]
        entries = list(_crossings(classified))
        crossings = [_bracket("enters" if state == "within" else "leaves", lo, hi)
                     for lo, hi, state in entries]
        within = [i for i, (_, status) in enumerate(in_domain) if status == "within"]
        first = _bracket("none_observed")
        persistent = _bracket("none_observed")
        if within:
            first_index = within[0]
            start_status = (
                "within_at_domain_boundary" if len(in_domain) < len(classified)
                else "within_at_lower_bound"
            )
            if first_index == 0:
                first = _bracket(start_status, right=in_domain[0][0])
            elif any(status == "no_converged_reference" for _, status in in_domain[:first_index]):
                first = _bracket("unresolved")
            else:
                first_entry = next(((lo, hi) for lo, hi, state in entries if state == "within"), None)
                first = _bracket("bracketed", *first_entry) if first_entry else _bracket("unresolved")

            if in_domain[-1][1] == "within":
                last_outside = max((i for i, (_, state) in enumerate(in_domain)
                                    if state == "outside"), default=-1)
                if any(status == "no_converged_reference"
                       for _, status in in_domain[last_outside + 1:]):
                    persistent = _bracket("unresolved")
                elif last_outside == -1:
                    persistent = first
                else:
                    later_within = next(i for i in within if i > last_outside)
                    persistent = _bracket(
                        "bracketed", in_domain[last_outside][0], in_domain[later_within][0],
                    )
            elif in_domain[-1][1] == "outside":
                persistent = _bracket("not_persistent")
            else:
                persistent = _bracket("unresolved")
        elif any(status not in {"outside", "out_of_domain"} for _, status in classified):
            first = persistent = _bracket("unresolved")
        thresholds[name] = dict(first_crossing=first, persistent=persistent, crossings=crossings)
    return thresholds


def _provenance(params):
    paths = [
        Path(__file__).resolve(), CONFIG, ROOT / "src" / "dwt" / "potentials.py",
        ROOT / "src" / "dwt" / "semiclassical.py", ROOT / "src" / "dwt" / "precision.py",
        ROOT / "src" / "dwt" / "solvers" / "sinc_dvr.py",
    ]
    return dict(
        git_commit=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        timestamp_utc=datetime.now(UTC).isoformat(),
        includes_uncommitted_changes=bool(subprocess.check_output(
            ["git", "status", "--porcelain", "--", *(str(path.relative_to(ROOT)) for path in paths)],
            cwd=ROOT, text=True,
        ).strip()),
        python=platform.python_version(), numpy=np.__version__, mpmath=mp.__version__,
        python_flint=flint.__version__, params=params,
        method="Midpoint parity sinc-DVR, cross-parity float64 and Flint eigensolves",
        source_sha256={path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                       for path in paths},
    )


def _save(output, scan):
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(".tmp")
    temporary.write_text(json.dumps(scan, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    temporary.replace(output)


def run_scan(output=OUTPUT):
    params = load_config()
    metadata = _provenance(params)
    if output.exists():
        scan = json.loads(output.read_text(encoding="utf-8"))
        for key in ("source_sha256", "params", "python", "numpy", "mpmath", "python_flint"):
            if scan["metadata"][key] != metadata[key]:
                raise ValueError(f"Cannot resume with changed {key}; specify a fresh --output path.")
    else:
        scan = dict(metadata=metadata, status="in_progress", points=[], thresholds={})
    rows = {Fraction(row["S0_exact"]): row for row in scan["points"]}

    def add_point(action):
        if action not in rows:
            rows[action] = compute_point(action, params)
            scan["points"] = [rows[key] for key in sorted(rows)]
            _save(output, scan)
            print(f"S0={float(action):.9g}  {rows[action]['reference']['status']}", flush=True)

    lower, upper, step = (Fraction(params[key]) for key in ("s0_min", "s0_max", "coarse_step"))
    coarse_grid = {lower + i * step for i in range(int((upper - lower) // step) + 1)}
    coarse_grid.update({upper, *(Fraction(value) for value in params["anchors"])})
    for action in sorted(coarse_grid):
        add_point(action)

    width = Fraction(params["threshold_bracket_width"])
    while True:
        new_points = set()
        for name in FORMULAS:
            classified = _classified_points(scan["points"], name, params["threshold_error"])
            for left, right, _ in _crossings(classified):
                if right - left <= width:
                    continue
                candidates = (left + (right - left) * weight
                              for weight in (Fraction(1, 2), Fraction(1, 4), Fraction(3, 4)))
                new_points.update(action for action in candidates if action not in rows)
        if not new_points:
            break
        for action in sorted(new_points):
            add_point(action)

    scan["thresholds"] = summarize_thresholds(scan["points"], params)
    scan["status"] = "complete"
    _save(output, scan)
    return scan


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    run_scan(parser.parse_args().output)
