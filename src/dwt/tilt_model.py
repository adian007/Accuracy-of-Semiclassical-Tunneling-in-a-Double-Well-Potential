"""Reduced spectral model of a tilted well in the untilted energy basis."""

import numpy as np
from scipy.fft import ifft
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar

from dwt.dynamics import periodic_grid


class TiltBasis:
    """Project the tilt and half-space measurement onto low untilted modes."""

    def __init__(self, potential, L, n, size):
        if not 2 <= size <= n or n % 2:
            raise ValueError("Use an even grid and at least two basis states")
        x, _, k = periodic_grid(L, n)
        indices = np.arange(n)
        kinetic = ifft(k**2 / 2).real[(indices[:, None] - indices) % n]
        energies, states = eigh(
            kinetic + np.diag(potential(x)), subset_by_index=(0, size - 1)
        )
        states[:, 1] *= np.copysign(1, (states[:, 0] * x) @ states[:, 1])
        self.energies = energies - energies[0]
        self.position = states.T @ (x[:, None] * states)
        left_half = states[x < 0]
        self.left_half = left_half.T @ left_half

    def peaks(self, force, size, samples):
        """Return peaks for a truncated tilted Hamiltonian and the original observables."""
        if not 2 <= size <= len(self.energies):
            raise ValueError("Requested size is outside the prepared basis")
        energies, modes = eigh(
            np.diag(self.energies[:size]) + force * self.position[:size, :size]
        )
        energies -= energies[0]
        initial = (modes[0] + modes[1]) / np.sqrt(2)
        target = (modes[0] - modes[1]) / np.sqrt(2)
        weights = initial * target
        half_space = modes.T @ self.left_half[:size, :size] @ modes

        def amplitudes(times):
            return initial[:, None] * np.exp(-1j * energies[:, None] * times)

        def spatial(state):
            return np.sum(state.conj() * (half_space @ state), axis=0).real

        state = amplitudes(samples)
        curves = (abs(target @ state)**2, spatial(state))
        localized = _peak(samples, curves[0], lambda t: abs(weights @ np.exp(-1j * energies * t))**2)
        half = _peak(samples, curves[1], lambda t: spatial(amplitudes(np.array([t])))[0])
        pair = initial[:2]
        pair_half_space = half_space[:2, :2]
        # The analytic maxima of the isolated tilted pair over one beat.
        pair_localized = np.sum(abs(weights[:2]))**2
        pair_spatial = (pair**2) @ np.diag(pair_half_space) + 2 * abs(
            pair[0] * pair[1] * pair_half_space[0, 1]
        )
        return {
            "projected_peak_time": localized[0], "projected_peak": localized[1],
            "half_space_peak_time": half[0], "half_space_peak": half[1],
            "tilted_gap": float(energies[1]),
            "tilted_pair_projected_peak": float(pair_localized),
            "tilted_pair_half_space_peak": float(pair_spatial),
        }


def _peak(times, values, observable):
    i = int(np.argmax(values))
    if i == 0 or i == len(times) - 1:
        raise ValueError("Peak is outside the open observation window")
    result = minimize_scalar(
        lambda t: -observable(t), bounds=(times[i - 1], times[i + 1]), method="bounded"
    )
    if not result.success:
        raise RuntimeError(result.message)
    return float(result.x), float(-result.fun)
