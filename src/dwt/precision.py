from math import ceil, log2
from operator import index

import mpmath as mp
from flint import acb_mat, arb, arb_mat, ctx


def _as_arb(value):
    if isinstance(value, mp.mpf) and mp.isfinite(value):
        # Transfer the exact binary value instead of rounding through float.
        sign, mantissa, exponent, _ = value._mpf_
        return arb((-mantissa if sign else mantissa, exponent))
    return arb(value)


def mp_lowest_pair(g, *, dps=50, n=None, L=None):
    """Return the ground-doublet levels from high-precision midpoint sinc-DVR."""
    return mp_parity_pair(g, 0, dps=dps, n=n, L=L)


def mp_parity_pair(g, level, *, dps=50, n=None, L=None):
    """Return the indexed even and odd energies, counted from zero in each sector.

    L is the half-width and n is the number of midpoint nodes per parity block.
    The Flint eigensolver evaluates the finite matrices at the requested
    precision. Domain and grid errors must be assessed by refinement.
    """
    dps = index(dps)
    level = index(level)
    if dps < 2:
        raise ValueError("dps must be at least 2")
    if level < 0:
        raise ValueError("level must be nonnegative")
    with mp.workdps(dps + 10), ctx.workprec(ceil((dps + 10) * log2(10))):
        coupling = mp.mpf(g)
        if not mp.isfinite(coupling) or coupling <= 0:
            raise ValueError("g must be positive and finite")
        half_width = 1 / (2 * mp.sqrt(coupling)) + 10 if L is None else mp.mpf(L)
        if not mp.isfinite(half_width) or half_width <= 0:
            raise ValueError("L must be positive and finite")
        n = int(mp.ceil(half_width / mp.mpf("0.16"))) if n is None else index(n)
        if n < 1:
            raise ValueError("n must be positive")
        if level >= n:
            raise ValueError("level must be smaller than the parity block size")

        g_arb = _as_arb(coupling)
        dx = _as_arb(half_width) / n
        inv_dx2 = 1 / dx**2
        kinetic = [arb.pi()**2 * inv_dx2 / 6]
        kinetic.extend((-1)**k * inv_dx2 / k**2 for k in range(1, 2 * n))
        potential = [
            (g_arb / 2) * (((2 * i + 1) * dx / 2)**2 - 1 / (4 * g_arb))**2
            for i in range(n)
        ]
        energies = []
        for parity in (1, -1):
            block = arb_mat([
                [
                    kinetic[abs(i - j)] + parity * kinetic[i + j + 1]
                    + (potential[i] if i == j else 0)
                    for j in range(n)
                ]
                for i in range(n)
            ])
            eigenvalues = acb_mat(block).eig(algorithm="approx")
            real_parts = (value.real.mid() for value in eigenvalues)
            energy = min(real_parts) if level == 0 else sorted(real_parts)[level]
            mantissa, exponent = energy.man_exp()
            energies.append(mp.ldexp(int(mantissa), int(exponent)))
        return energies[0], energies[1]


def arb_enclose_matrix_eigs(H_mp, prec_bits=256):
    """python-flint acb_mat eig enclosure; matrix-only certificate."""
    with ctx.workprec(index(prec_bits)):
        matrix = arb_mat([
            [_as_arb(H_mp[i, j]) for j in range(H_mp.cols)]
            for i in range(H_mp.rows)
        ])
        return acb_mat(matrix).eig(multiple=True)
