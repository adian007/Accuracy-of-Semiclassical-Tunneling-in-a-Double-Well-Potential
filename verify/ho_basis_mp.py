"""Arbitrary-precision parity Galerkin solver for the quartic double well."""

import argparse
import json
import os
import platform
from datetime import datetime, timezone
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "4"

import mpmath as mp
import numpy as np
from scipy.linalg import eig_banded


def parity_bands(size, parity, g, frequency):
    """Build the diagonal and two upper bands in one parity sector."""
    diagonal = []
    upper = []
    second = []
    for i in range(size):
        n = 2 * i + parity
        y2_diagonal = (2 * n + 1) / (2 * frequency)
        y2_upper = mp.sqrt((n + 1) * (n + 2)) / (2 * frequency)
        y2_lower_squared = n * (n - 1) / (4 * frequency**2)
        y2_next_diagonal = (2 * n + 5) / (2 * frequency)
        y2_next_upper = mp.sqrt((n + 3) * (n + 4)) / (2 * frequency)
        diagonal.append(
            frequency * (2 * n + 1) / 4
            - y2_diagonal / 4
            + g * (y2_diagonal**2 + y2_upper**2 + y2_lower_squared) / 2
            + 1 / (32 * g)
        )
        upper.append(
            y2_upper * (
                -(frequency**2) / 2 - mp.mpf(1) / 4
                + g * (y2_diagonal + y2_next_diagonal) / 2
            )
        )
        second.append(g * y2_upper * y2_next_upper / 2)
    return diagonal, upper, second


def solve_shifted(bands, vector, shift):
    """Solve a symmetric pentadiagonal system with a banded LDL transpose."""
    diagonal, upper, second = bands
    pivots = []
    lower_one = [mp.mpf(0)]
    lower_two = [mp.mpf(0)]
    forward = []
    size = len(diagonal)
    for i in range(size):
        pivot = diagonal[i] - shift
        value = vector[i]
        if i >= 2:
            lower_two.append(second[i - 2] / pivots[i - 2])
            pivot -= lower_two[i] ** 2 * pivots[i - 2]
            value -= lower_two[i] * forward[i - 2]
        elif i == 1:
            lower_two.append(mp.mpf(0))
        if i >= 1:
            entry = upper[i - 1]
            if i >= 2:
                entry -= lower_two[i] * pivots[i - 2] * lower_one[i - 1]
            lower_one.append(entry / pivots[i - 1])
            pivot -= lower_one[i] ** 2 * pivots[i - 1]
            value -= lower_one[i] * forward[i - 1]
        pivots.append(pivot)
        forward.append(value)
    solution = [value / pivot for value, pivot in zip(forward, pivots)]
    for i in range(size - 1, -1, -1):
        if i + 1 < size:
            solution[i] -= lower_one[i + 1] * solution[i + 1]
        if i + 2 < size:
            solution[i] -= lower_two[i + 2] * solution[i + 2]
    return solution


def multiply(bands, vector):
    diagonal, upper, second = bands
    product = [a * b for a, b in zip(diagonal, vector)]
    for offset, band in enumerate((upper, second), start=1):
        for i in range(len(vector) - offset):
            product[i] += band[i] * vector[i + offset]
            product[i + offset] += band[i] * vector[i]
    return product


def eigenpair(size, parity, g, frequency):
    """Return the lowest Ritz energy and the full-space residual norm."""
    # Include two extra basis functions to evaluate the unprojected residual.
    bands = parity_bands(size + 2, parity, g, frequency)
    diagonal, upper, second = bands
    lower_bands = np.zeros((3, size))
    lower_bands[0] = diagonal[:size]
    lower_bands[1, :-1] = upper[:size - 1]
    lower_bands[2, :-2] = second[:size - 2]
    values, vectors = eig_banded(
        lower_bands, lower=True, select="i", select_range=(0, 1)
    )
    shift = mp.mpf(float(values[0])) - mp.mpf("1e-8")
    vector = [mp.mpf(float(x)) for x in vectors[:, 0]]
    projected = tuple(band[:size] for band in bands)
    for _ in range(max(6, (mp.mp.dps + 7) // 8)):
        vector = solve_shifted(projected, vector, shift)
        norm = mp.norm(vector)
        vector = [x / norm for x in vector]

    energy = mp.fdot(vector, multiply(projected, vector))
    vector.extend((mp.mpf(0), mp.mpf(0)))
    residual = mp.norm([
        hv - energy * v for hv, v in zip(multiply(bands, vector), vector)
    ])
    return energy, residual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--g", default="0.007", help="Quartic coupling as a decimal string")
    parser.add_argument("--output", type=Path, default=(
        Path(__file__).resolve().parents[1] / "results" / "verification" / "T006.json"
    ))
    args = parser.parse_args()
    mp.mp.dps = 100
    g = mp.mpf(args.g)
    if not mp.isfinite(g) or g <= 0:
        parser.error("--g must be finite and positive")
    frequencies = ("0.75", "1.25", "1.75")
    sizes = (64, 96, 128, 192, 256)
    convergence = []
    for frequency in frequencies:
        for size in sizes:
            even, even_residual = eigenpair(size, 0, g, mp.mpf(frequency))
            odd, odd_residual = eigenpair(size, 1, g, mp.mpf(frequency))
            convergence.append({
                "basis_frequency": frequency,
                "basis_size_per_parity": size,
                "even_energy": mp.nstr(even, 55),
                "odd_energy": mp.nstr(odd, 55),
                "splitting": mp.nstr(odd - even, 55),
                "even_full_residual_norm": mp.nstr(even_residual, 12),
                "odd_full_residual_norm": mp.nstr(odd_residual, 12),
            })
    result = {
        "metadata": {
            "git_commit": None,
            "git_commit_note": "Blind calculation generated before runner commit.",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python": platform.python_version(),
            "numpy": np.__version__,
            "mpmath": mp.__version__,
            "params": {
                "g": str(g),
                "working_decimal_digits": mp.mp.dps,
                "basis_frequencies": frequencies,
                "basis_sizes_per_parity": sizes,
            },
            "method": (
                "Parity-resolved harmonic-oscillator Rayleigh–Ritz. SciPy "
                "banded eigensolver seed, mpmath shifted inverse iteration, "
                "and residual on the full two-band support of Hψ."
            ),
        },
        "convergence": convergence,
        "reported": convergence[-1],
    }
    path = args.output
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
