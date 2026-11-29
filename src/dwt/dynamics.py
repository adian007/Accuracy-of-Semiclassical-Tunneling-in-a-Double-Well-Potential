"""Real-time propagation in canonical units (hbar = mass = 1)."""

from operator import index

import numpy as np
from scipy.fft import fft, fftfreq, ifft
from scipy.linalg import eigh


def periodic_grid(L, n):
    """Midpoint grid on [-L, L) and its FFT momenta."""
    n = index(n)
    if not np.isfinite(L) or L <= 0 or n < 2:
        raise ValueError("L must be positive and n must be at least two")
    dx = 2 * L / n
    x = (np.arange(n) + 0.5 - n / 2) * dx
    return x, dx, 2 * np.pi * fftfreq(n, d=dx)


def localized_doublet(pot, L, n):
    """Return unit-quadrature-norm right and left states of an even potential."""
    x, dx, k = periodic_grid(L, n)
    if n % 2:
        raise ValueError("Doublet construction requires an even grid size")
    values = np.broadcast_to(pot(x), x.shape)
    if not np.allclose(values, values[::-1], rtol=1e-13, atol=1e-13):
        raise ValueError("Doublet construction requires an even potential")
    kernel = ifft(k**2 / 2).real
    offsets = np.arange(n // 2)
    direct = kernel[(offsets[:, None] - offsets) % n]
    direct[np.diag_indices(n // 2)] += values[n // 2:]
    reflected = kernel[(offsets[:, None] + offsets + 1) % n]
    states = []
    for parity in (1, -1):
        _, vectors = eigh(direct + parity * reflected, subset_by_index=(0, 0))
        half = vectors[:, 0]
        states.append(np.concatenate((parity * half[::-1], half)) / np.sqrt(2 * dx))
    even, odd = states
    dipole = dx * np.dot(even, x * odd)
    odd *= np.copysign(1, dipole)
    return (even + odd) / np.sqrt(2), (even - odd) / np.sqrt(2), abs(float(dipole))


def split_operator(psi0, pot, dt, n_steps, L, n, *, target=None, return_diagnostics=False):
    """Apply Strang FFT steps to samples on the midpoint grid.

    Return right-half probability and the maximum absolute norm drift by
    default. Diagnostics add the sampled times, energy drift and, when a
    target state is supplied, the overlap probability with that state.
    The initial sample is included and the input state is left intact.
    """
    n_steps = index(n_steps)
    if not np.isfinite(dt) or dt <= 0 or n_steps < 0:
        raise ValueError("dt must be positive and n_steps nonnegative")
    x, dx, k = periodic_grid(L, n)
    psi = np.array(psi0(x) if callable(psi0) else psi0, dtype=complex, copy=True)
    raw = np.broadcast_to(pot(x), x.shape)
    if np.iscomplexobj(raw) or not np.all(np.isfinite(raw)):
        raise ValueError("The potential must be real and finite")
    if psi.shape != x.shape or not np.all(np.isfinite(psi)):
        raise ValueError("Expected one finite initial amplitude per grid point")
    if not np.any(psi):
        raise ValueError("The initial state must have positive norm")
    if target is not None:
        if not return_diagnostics:
            raise ValueError("Target overlap requires diagnostics")
        target = np.asarray(target)
        if target.shape != x.shape or not np.all(np.isfinite(target)):
            raise ValueError("Expected one finite target amplitude per grid point")
        if not np.isclose(dx * np.vdot(target, target).real, 1):
            raise ValueError("Target state must have unit quadrature norm")

    kinetic = k**2 / 2
    kick = np.exp(-0.5j * dt * raw)
    drift = np.exp(-1j * dt * kinetic)
    right = np.empty(n_steps + 1)
    energy = np.empty(n_steps + 1) if return_diagnostics else None
    overlap = np.empty(n_steps + 1) if target is not None else None
    right_mask = x > 0
    center_mask = x == 0
    max_norm_drift = 0.0
    for step in range(n_steps + 1):
        density = abs(psi)**2
        norm = float(dx * density.sum())
        if step == 0:
            initial_norm = norm
        max_norm_drift = max(max_norm_drift, abs(norm - initial_norm))
        right[step] = dx * (density[right_mask].sum() + 0.5 * density[center_mask].sum())
        if energy is not None:
            energy[step] = dx * (np.dot(kinetic, abs(fft(psi))**2) / n + np.dot(raw, density))
        if overlap is not None:
            overlap[step] = abs(dx * np.vdot(target, psi))**2
        if step < n_steps:
            psi = kick * ifft(drift * fft(kick * psi))

    if not return_diagnostics:
        return right, max_norm_drift
    return {
        "times": dt * np.arange(n_steps + 1),
        "right_probability": right,
        "target_probability": overlap,
        "norm_drift": max_norm_drift,
        "initial_energy": float(energy[0]),
        "energy_drift": float(np.max(abs(energy - energy[0]))),
    }
