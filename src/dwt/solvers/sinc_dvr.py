from math import ceil, fsum, isfinite

import numpy as np
from numpy import ndarray
from scipy.linalg import eigh


def kinetic_matrix(n: int, dx: float, mass=1.0, hbar=1.0) -> "ndarray":
    """Colbert–Miller T_ij (docs/methods.md)."""
    offsets = np.arange(1, n)
    diagonals = np.empty(n)
    diagonals[0] = np.pi**2 / 3
    diagonals[1:] = 2 * (-1.0)**offsets / offsets**2
    indices = np.arange(n)
    return (hbar**2 / (2 * mass * dx**2)) * diagonals[abs(indices[:, None] - indices)]


def lowest_levels(pot, n_levels, L, n) -> "ndarray":
    """Full-grid DVR on [−L,L]; eigh; ascending."""
    grid, dx = np.linspace(-L, L, n, retstep=True)
    hamiltonian = kinetic_matrix(n, dx)
    hamiltonian[np.diag_indices(n)] += pot(grid)
    return eigh(hamiltonian, eigvals_only=True, subset_by_index=(0, n_levels - 1))


def _parity_pair(pot, L, n):
    """Diagonalize both parity blocks on a reflected midpoint grid."""
    dx = L / n
    indices = np.arange(n)
    x = (indices + 0.5) * dx
    direct = kinetic_matrix(n, dx)
    direct[np.diag_indices(n)] += np.asarray(pot(x), dtype=float)
    reflected_offsets = indices[:, None] + indices + 1
    reflected = (-1.0)**reflected_offsets / (dx * reflected_offsets)**2
    e_even, even = eigh(direct + reflected, subset_by_index=(0, 0))
    e_odd, odd = eigh(direct - reflected, subset_by_index=(0, 0))
    left, right = odd[:, 0], even[:, 0]

    # Subtract the two eigenvector equations after contracting with the
    # opposite eigenvector. The common Hamiltonian cancels algebraically.
    reflected_right = (fsum(row * right) for row in reflected)
    overlap = fsum(left * right)
    gap = -2 * fsum(value * weight for value, weight in zip(reflected_right, left)) / overlap
    center = (e_even[0] + e_odd[0]) / 2
    return (
        float(center - gap / 2),
        float(center + gap / 2),
        gap,
        float(e_odd[0] - e_even[0]),
    )


def lowest_pair(pot, *, rtol=1e-12, return_info=False):
    """Return the lowest even and odd levels of an even potential.

    Refine the half-width L and half-grid point count n until both level
    changes satisfy rtol on two successive refinements. Optional history
    includes the gap before rounding the returned energies.
    """
    if not isfinite(rtol) or rtol <= 0:
        raise ValueError("rtol must be positive and finite")
    minima = getattr(pot, "x_min", (0.0,))
    well_edge = max(abs(float(x)) for x in minima)
    width = float(getattr(pot, "omega", 1.0))**-0.5
    history = []
    consecutive = 0
    for step in range(10):
        L = well_edge + (5 + step) * width
        n = ceil(L / (0.44 * 0.85**step * width))
        even, odd, gap, direct_gap = _parity_pair(pot, L, n)
        levels = np.array([even, odd])
        if history:
            previous = history[-1]
            old_levels = np.array([previous["E_even"], previous["E_odd"]])
            converged = np.all(np.abs(levels - old_levels) <= rtol * np.abs(levels))
            consecutive = consecutive + 1 if converged else 0
        history.append({
            "L": L, "n": n, "E_even": even, "E_odd": odd,
            "gap": gap, "direct_gap": direct_gap,
        })
        if consecutive >= 2:
            return (even, odd, {"L": L, "n": n, "history": history}) if return_info else (even, odd)
    raise RuntimeError("parity eigenvalues did not converge in the refinement budget")
