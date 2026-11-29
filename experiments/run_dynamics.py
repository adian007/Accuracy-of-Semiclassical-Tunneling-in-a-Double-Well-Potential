"""Benchmark split-operator transfer times against the sinc-DVR doublet."""

import hashlib
import json
import platform
import subprocess
import tomllib
from datetime import UTC, datetime
from pathlib import Path

import mpmath
import numpy as np

from dwt.dynamics import localized_doublet, split_operator
from dwt.potentials import tilted, zj_double_well
from dwt.solvers.sinc_dvr import lowest_pair


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "experiments" / "configs" / "dynamics.toml"


def peak(times, probability):
    """Estimate the sampled maximum by a local three-point parabola."""
    i = int(np.argmax(probability))
    if i == 0 or i == len(times) - 1:
        raise ValueError("Transfer peak is outside the open observation window")
    left, center, right = probability[i - 1:i + 2]
    curvature = left - 2 * center + right
    if curvature >= 0:
        return float(times[i]), float(center)
    offset = 0.5 * (left - right) / curvature
    return float(times[i] + offset * (times[1] - times[0])), float(
        center - 0.5 * curvature * offset**2
    )


def run_cases(params, ratios):
    cases = []
    for g in params["couplings"]:
        base = zj_double_well(g)
        _, _, dvr = lowest_pair(base, return_info=True)
        gap = dvr["history"][-1]["gap"]
        states = [localized_doublet(base, run["L"], run["n"]) for run in params["runs"]]
        _, _, dipole = states[-1]
        for ratio in ratios:
            force = ratio * gap / (2 * dipole)
            bias = 2 * force * dipole
            geometric_bias = force * (base.x_min[1] - base.x_min[0])
            expected_peak = float(np.pi / np.hypot(gap, bias))
            expected_amplitude = gap**2 / (gap**2 + bias**2)
            rows = []
            for run, (right, left, local_dipole) in zip(params["runs"], states, strict=True):
                dt, L, n = (run[key] for key in ("dt", "L", "n"))
                n_steps = int(np.ceil(params["finish_peak_factor"] * expected_peak / dt))
                trace = split_operator(
                    right, tilted(base, force), dt, n_steps, L, n,
                    target=left, return_diagnostics=True,
                )
                time, amplitude = peak(trace["times"], trace["target_probability"])
                spatial_left = 1 - trace["right_probability"]
                spatial_time, spatial_amplitude = peak(trace["times"], spatial_left)
                initial_left = float(spatial_left[0])
                predicted_spatial = initial_left + (1 - 2 * initial_left) * expected_amplitude
                rows.append({
                    **run, "n_steps": n_steps, "dipole": local_dipole,
                    "peak_time": time, "time_relative_error": float(time / expected_peak - 1),
                    "transfer_probability": amplitude,
                    "probability_error": float(amplitude - expected_amplitude),
                    "spatial_peak_time": spatial_time,
                    "initial_left_half_probability": initial_left,
                    "left_half_peak_probability": spatial_amplitude,
                    "left_half_two_level_prediction": float(predicted_spatial),
                    "left_half_probability_error": float(spatial_amplitude - predicted_spatial),
                    "initial_energy": trace["initial_energy"],
                    "energy_drift": trace["energy_drift"],
                    "norm_drift": trace["norm_drift"],
                })
            final = rows[-1]
            # Check the last step-halving and each subsequent spatial refinement.
            grid_index = next(i for i, row in enumerate(rows) if row["refinement"] == "grid")
            pairs = list(zip(rows[grid_index - 2:], rows[grid_index - 1:]))
            time_change = max(abs(b["peak_time"] - a["peak_time"]) / expected_peak for a, b in pairs)
            probability_change = max(
                abs(b[key] - a[key])
                for a, b in pairs
                for key in ("transfer_probability", "left_half_peak_probability")
            )
            cases.append({
                "g": g, "S0": 1 / (6 * g), "dvr_gap": gap, "dvr_history": dvr["history"],
                "force": force, "bias": bias, "geometric_bias": geometric_bias,
                "bias_over_gap": ratio, "expected_peak_time": float(expected_peak),
                "expected_transfer_probability": expected_amplitude,
                "expected_probability_geometric_bias": gap**2 / (gap**2 + geometric_bias**2),
                "probability_error_geometric_bias": (
                    final["transfer_probability"] - gap**2 / (gap**2 + geometric_bias**2)
                ),
                "max_final_time_refinement_change": float(time_change),
                "max_final_probability_refinement_change": probability_change,
                "time_matches": abs(final["time_relative_error"]) <= params["transfer_time_rtol"],
                "amplitude_matches": max(
                    abs(final["probability_error"]), abs(final["left_half_probability_error"])
                ) <= params["tilt_probability_atol"],
                "refinements_pass": max(time_change, probability_change) <= params["refinement_atol"],
                "refinements": rows,
            })
    return cases


def run_experiment(name, include_tilt):
    params = tomllib.loads(CONFIG.read_text(encoding="utf-8"))
    rows = run_cases(params, params["bias_ratios"] if include_tilt else [0.0])
    paths = [
        CONFIG, Path(__file__).resolve(), ROOT / "src" / "dwt" / "dynamics.py",
        ROOT / "src" / "dwt" / "potentials.py",
        ROOT / "src" / "dwt" / "solvers" / "sinc_dvr.py",
    ]
    if include_tilt:
        paths.append(ROOT / "experiments" / "run_tilt.py")
    result = {
        "metadata": {
            "git_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
            "includes_uncommitted_changes": bool(subprocess.check_output(
                ["git", "status", "--porcelain", "--", *(str(path.relative_to(ROOT)) for path in paths)],
                cwd=ROOT, text=True,
            ).strip()),
            "timestamp_utc": datetime.now(UTC).isoformat(),
            "python": platform.python_version(),
            "numpy": np.__version__,
            "mpmath": mpmath.__version__,
            "params": params,
            "method": "FFT Strang propagation of a Fourier-grid localized doublet with independent sinc-DVR gap",
            "source_sha256": {
                path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in paths
            },
        },
        "cases": rows,
    }
    output = ROOT / "results" / "processed" / f"{name}.json"
    output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    criterion = "amplitude_matches" if include_tilt else "time_matches"
    return all(row[criterion] and row["refinements_pass"] for row in rows)


if __name__ == "__main__":
    raise SystemExit(0 if run_experiment("dynamics", include_tilt=False) else 1)
