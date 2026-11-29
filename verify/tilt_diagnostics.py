"""Distinguish changes in doublet parameters from higher-state contributions."""

import hashlib
import json
import platform
import subprocess
from datetime import UTC, datetime
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar


def peak(times, observable):
    i = int(np.argmax([observable(t) for t in times]))
    if i in (0, len(times) - 1):
        raise ValueError("Peak outside the open observation window")
    result = minimize_scalar(
        lambda t: -observable(t), bounds=(times[i - 1], times[i + 1]), method="bounded"
    )
    if not result.success:
        raise RuntimeError(result.message)
    return float(result.x), float(-result.fun)


def diagnose(rows, tolerance, window_factor):
    g = rows[0]["g"]
    final = rows[0]["refinements"][-1]
    n, L = final["n"], final["L"]
    dx = 2 * L / n
    indices = np.arange(n)
    x = (indices + 0.5 - n / 2) * dx
    k = 2 * np.pi * np.fft.fftfreq(n, dx)
    kinetic = np.fft.ifft(k**2 / 2).real
    a = 1 / (2 * np.sqrt(g))
    hamiltonian = kinetic[(indices[:, None] - indices) % n] + np.diag(
        (x**2 - a**2)**2 / (8 * a**2)
    )
    _, vectors = eigh(hamiltonian, subset_by_index=(0, 1))
    even, odd = vectors.T
    odd *= np.copysign(1, (even * x) @ odd)
    right = (even + odd) / np.sqrt(2)
    left = (even - odd) / np.sqrt(2)
    mask = x < 0
    cases = []
    for row in rows:
        energies, basis = eigh(hamiltonian + np.diag(row["force"] * x))
        energies -= energies[0]
        coefficients = basis.T @ right
        weights = (basis.T @ left) * coefficients
        times = np.linspace(0, window_factor * row["expected_peak_time"], 401)

        def full(t):
            return abs(weights @ np.exp(-1j * energies * t))**2

        def spatial(t):
            psi = basis[mask] @ (coefficients * np.exp(-1j * energies * t))
            return np.vdot(psi, psi).real

        full_time, full_max = peak(times, full)
        _, spatial_max = peak(times, spatial)
        # The two phases can align, giving the square of the sum of the
        # magnitudes. Truncation retains the physical overlaps.
        low_max = float(np.sum(abs(weights[:2]))**2)
        low_left_modes = basis[mask, :2] * coefficients[:2]
        low_spatial_max = float(
            np.sum(low_left_modes**2)
            + 2 * abs(low_left_modes[:, 0] @ low_left_modes[:, 1])
        )
        bare = row["expected_transfer_probability"]
        prediction = row["refinements"][-1]["left_half_two_level_prediction"]
        projected_error = full_max - bare
        spatial_error = spatial_max - prediction
        matches = max(abs(projected_error), abs(spatial_error)) <= tolerance
        if matches != row["amplitude_matches"]:
            raise RuntimeError(f"Classification changed at g={g}, b/gap={row['bias_over_gap']}")
        cases.append({
            "g": g, "bias_over_gap": row["bias_over_gap"],
            "full_projected_peak": full_max,
            "full_spatial_peak": spatial_max,
            "full_projected_peak_time": full_time,
            "two_tilted_states_projected_peak": low_max,
            "two_tilted_states_spatial_peak": low_spatial_max,
            "two_tilted_states_spatial_minus_bare": low_spatial_max - prediction,
            "full_spatial_minus_two_tilted_states": spatial_max - low_spatial_max,
            "tilted_doublet_gap": float(energies[1]),
            "bare_two_level_peak": bare,
            "two_tilted_states_minus_bare": low_max - bare,
            "full_minus_two_tilted_states": full_max - low_max,
            "initial_weight_above_tilted_doublet": float(np.sum(coefficients[2:]**2)),
            "target_weight_above_tilted_doublet": float(np.sum((basis[:, 2:].T @ left)**2)),
            "full_projected_error": projected_error,
            "full_spatial_error": spatial_error,
            "matches_original_tolerance": matches,
        })
    return cases


def main():
    root = Path(__file__).resolve().parents[1]
    source = root / "results" / "processed" / "tilt.json"
    data = source.read_bytes()
    scan = json.loads(data)
    params = scan["metadata"]["params"]
    cases = [
        case
        for g in params["couplings"]
        for case in diagnose(
            [row for row in scan["cases"] if row["g"] == g],
            params["tilt_probability_atol"], params["finish_peak_factor"],
        )
    ]
    output = root / "results" / "verification" / "tilt_diagnostics.json"
    record = {
        "metadata": {
            "git_commit": subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip(),
            "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "input_sha256": hashlib.sha256(data).hexdigest(),
            "timestamp_utc": datetime.now(UTC).isoformat(),
            "python": platform.python_version(), "numpy": np.__version__, "mpmath": mp.__version__,
            "params": {"probability_atol": params["tilt_probability_atol"], "grid": params["runs"][-1]},
            "method": "Full Fourier-grid spectral propagation and tilted doublet truncation",
        },
        "cases": cases,
    }
    output.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
