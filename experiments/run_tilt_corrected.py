"""Rerun the original tilt cases with a reduced model and fresh Strang references."""

import hashlib
import json
import platform
import subprocess
import tomllib
from datetime import UTC, datetime
from pathlib import Path

import mpmath
import numpy as np
from run_dynamics import peak

from dwt.dynamics import localized_doublet, split_operator
from dwt.potentials import tilted, zj_double_well
from dwt.tilt_model import TiltBasis


def run_cases(original, sizes):
    params = original["metadata"]["params"]
    tolerance = params["tilt_probability_atol"]
    grid = params["runs"][-1]
    dt, L, n = (grid[key] for key in ("dt", "L", "n"))
    cases = []
    for g in params["couplings"]:
        base = zj_double_well(g)
        model = TiltBasis(base, L, n, max(sizes))
        right, left, _ = localized_doublet(base, L, n)
        for case in (row for row in original["cases"] if row["g"] == g):
            parameters = case["refinements"][-1]
            steps = parameters["n_steps"]
            force = case["force"]
            trace = split_operator(
                right, tilted(base, force), dt, steps, L, n,
                target=left, return_diagnostics=True,
            )
            reference = {
                "projected_peak": peak(trace["times"], trace["target_probability"])[1],
                "half_space_peak": peak(trace["times"], 1 - trace["right_probability"])[1],
            }
            old = {
                "projected_peak": parameters["transfer_probability"],
                "half_space_peak": parameters["left_half_peak_probability"],
            }
            replay_difference = max(abs(reference[key] - old[key]) for key in reference)
            if replay_difference > params["refinement_atol"]:
                raise ValueError(f"Strang reference replay changed for g={g}, F={force}")
            refinements = []
            for size in sizes:
                prediction = model.peaks(force, size, trace["times"])
                errors = {key: prediction[key] - reference[key] for key in reference}
                refinements.append({
                    "basis_size": size, **prediction, "signed_errors": errors,
                    "within_original_tolerance": max(map(abs, errors.values())) <= tolerance,
                })
            change = max(
                abs(refinements[-1][key] - refinements[-2][key]) for key in reference
            )
            cases.append({
                "g": g, "force": force, "bias_over_gap": case["bias_over_gap"],
                "strang_reference": reference, "strang_replay_difference": replay_difference,
                "original_model_matches": case["amplitude_matches"],
                "final_basis_change": change,
                "basis_converged": change <= params["refinement_atol"],
                "basis_refinements": refinements,
            })
    return cases


def main():
    root = Path(__file__).resolve().parents[1]
    config = root / "experiments" / "configs" / "tilt_corrected.toml"
    source = root / "results" / "processed" / "tilt.json"
    original_bytes = source.read_bytes()
    original = json.loads(original_bytes)
    sizes = tomllib.loads(config.read_text(encoding="utf-8"))["basis_sizes"]
    cases = run_cases(original, sizes)
    sources = [
        Path(__file__), config, root / "experiments" / "run_dynamics.py",
        *(root / "src" / "dwt" / name for name in ("tilt_model.py", "dynamics.py", "potentials.py")),
    ]
    record = {
        "metadata": {
            "git_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "includes_uncommitted_changes": bool(subprocess.check_output(
                ["git", "status", "--porcelain", "--", *(str(path.relative_to(root)) for path in sources)],
                cwd=root, text=True,
            ).strip()),
            "timestamp_utc": datetime.now(UTC).isoformat(),
            "python": platform.python_version(), "numpy": np.__version__, "mpmath": mpmath.__version__,
            "params": {**original["metadata"]["params"], "basis_sizes": sizes},
            "method": "Reduced spectral propagation compared with rerun Strang FFT",
            "original_tilt_sha256": hashlib.sha256(original_bytes).hexdigest(),
            "source_sha256": {
                path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in sources
            },
        },
        "cases": cases,
    }
    output = root / "results" / "processed" / "tilt_corrected.json"
    output.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    return all(
        case["basis_converged"] and case["basis_refinements"][-1]["within_original_tolerance"]
        for case in cases
    )


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
