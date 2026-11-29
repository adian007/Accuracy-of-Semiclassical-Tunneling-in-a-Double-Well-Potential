"""Classify the asymptotic tail and locate a sampled LL exit beyond the scan."""

import hashlib
import json
import platform
import subprocess
import tomllib
from datetime import UTC, datetime
from fractions import Fraction
from itertools import pairwise
from pathlib import Path

import mpmath as mp
import numpy as np

from dwt.semiclassical import delta_ll
from verify.ho_basis_mp import eigenpair


def evaluate(action, refinements, tolerance, cutoff):
    history = []
    for refinement in refinements:
        with mp.workdps(refinement["dps"]):
            g = mp.mpf(action.denominator) / (6 * action.numerator)
            size = refinement["basis_size"]
            frequency = mp.mpf(refinement["frequency"])
            even, even_residual = eigenpair(size, 0, g, frequency)
            odd, odd_residual = eigenpair(size, 1, g, frequency)
            gap = odd - even
            if gap <= 0:
                raise ValueError(f"Nonpositive parity gap at S0={action}")
            history.append({
                **refinement, "gap": mp.nstr(gap, 65),
                "full_residual_over_gap": mp.nstr((even_residual + odd_residual) / gap, 30),
            })
    with mp.workdps(refinements[-1]["dps"]):
        final = history[-1]
        gap = mp.mpf(final["gap"])
        uncertainty = max(
            mp.mpf(final["full_residual_over_gap"]),
            *(abs(mp.mpf(row["gap"]) / gap - 1) for row in history[:-1]),
        )
        ratio = delta_ll(g) / gap
        lower = ratio / (1 + uncertainty) - 1
        upper = ratio / (1 - uncertainty) - 1 if uncertainty < 1 else mp.inf
        if uncertainty > tolerance:
            status = "unconverged"
        elif lower >= cutoff or upper <= -cutoff:
            status = "outside"
        elif -cutoff < lower and upper < cutoff:
            status = "within"
        else:
            status = "threshold_uncertain"
        return {
            "S0_exact": str(action), "status": status,
            "reference_gap": final["gap"], "reference_uncertainty_indicator": mp.nstr(uncertainty, 30),
            "ll_signed_error": mp.nstr(ratio - 1, 30), "history": history,
        }


def run(params, scan):
    cutoff = mp.mpf(str(scan["metadata"]["params"]["threshold_error"]))
    tolerance = mp.mpf(params["reference_rtol"])
    ll_limit = mp.sqrt(mp.e / mp.pi) - 1
    limits = {
        name: ll_limit if name == "ll" else mp.mpf(0)
        for name in scan["thresholds"]
    }
    scope = {
        name: {
            "signed_error_limit": mp.nstr(limit, 40),
            "sampled_persistent": scan["thresholds"][name]["persistent"],
            "global_persistence": (
                "no_persistent_threshold" if abs(limit) > cutoff
                else "eventual_agreement_threshold_location_unresolved"
            ),
        }
        for name, limit in limits.items()
    }
    def point(action):
        first = evaluate(action, params["refinements"], tolerance, cutoff)
        if first["status"] != "unconverged":
            return first
        refined = evaluate(action, params["fallback_refinements"], tolerance, cutoff)
        return {**refined, "initial_attempt": first}

    points = {action: point(action) for action in map(Fraction, params["actions"])}
    ordered = sorted(points)
    bracket = next((
        (left, right) for left, right in pairwise(ordered)
        if points[left]["status"] == "within" and points[right]["status"] == "outside"
    ), None)
    if bracket is not None:
        left, right = bracket
        while right - left > Fraction(params["bracket_width"]):
            mid = (left + right) / 2
            points[mid] = point(mid)
            if points[mid]["status"] == "within":
                left = mid
            elif points[mid]["status"] == "outside":
                right = mid
            else:
                break
        bracket = {
            "S0_exact": [str(left), str(right)],
            "S0": [float(left), float(right)],
            "barrier_height": [float(3 * left / 16), float(3 * right / 16)],
        }
    return {
        "sampled_range": [scan["points"][0]["S0_exact"], scan["points"][-1]["S0_exact"]],
        "threshold_scope": scope, "ll_observed_exit_bracket": bracket,
        "ll_tail_points": [points[action] for action in sorted(points)],
    }


def main():
    root = Path(__file__).resolve().parents[1]
    config = root / "experiments" / "configs" / "threshold_tail.toml"
    scan_path = root / "results" / "processed" / "scan_S0.json"
    params = tomllib.loads(config.read_text(encoding="utf-8"))
    scan = json.loads(scan_path.read_bytes())
    sources = [
        Path(__file__).resolve(), config, scan_path, root / "src" / "dwt" / "semiclassical.py",
        root / "verify" / "ho_basis_mp.py",
    ]
    with mp.workdps(60):
        results = run(params, scan)
    results["metadata"] = {
        "git_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
        "includes_uncommitted_changes": bool(subprocess.check_output(
            ["git", "status", "--porcelain", "--", *(str(path.relative_to(root)) for path in sources)],
            cwd=root, text=True,
        ).strip()),
        "timestamp_utc": datetime.now(UTC).isoformat(),
        "python": platform.python_version(), "numpy": np.__version__, "mpmath": mp.__version__,
        "params": params,
        "method": "Analytic limiting-error classification and independently refined HO-basis parity gaps",
        "source_sha256": {
            path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in sources
        },
    }
    output = root / "results" / "processed" / "threshold_tail.json"
    output.write_text(json.dumps(results, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    return results["ll_observed_exit_bracket"] is not None and all(
        point["status"] in {"within", "outside"} for point in results["ll_tail_points"]
    )


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
