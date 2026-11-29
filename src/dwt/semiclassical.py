from operator import index

import mpmath as mp


def _coupling(g):
    g = mp.mpf(g)
    if not mp.isfinite(g) or g <= 0:
        raise ValueError("g must be positive and finite")
    return g


def xi(g):
    """e^{−1/(6g)}/√(πg)."""
    g = _coupling(g)
    return mp.exp(-1 / (6 * g)) / mp.sqrt(mp.pi * g)


def delta_instanton(g, loops=1):
    """2ξ(g)·Σ_{k<loops} c_k g^k, c=[1,−71/12,−6299/288] (ZJJ II 8.13a)."""
    loops = index(loops)
    if not 1 <= loops <= 3:
        raise ValueError("loops must be 1, 2, or 3")
    g = _coupling(g)
    terms = (1, -71 * g / 12, -6299 * g**2 / 288)
    return 2 * xi(g) * mp.fsum(terms[:loops])


def delta_excited_instanton(g, level):
    """Leading gap 2ξ(g)·(2/g)^N/N! for the doublet with index N.

    N counts the oscillator levels in a single well, starting at zero.
    This is a fixed-N, small-g asymptotic formula in the frozen §3 units.
    The ground-state loop corrections do not apply to excited doublets.
    """
    level = index(level)
    if level < 0:
        raise ValueError("level must be nonnegative")
    g = _coupling(g)
    return delta_instanton(g) * (2 / g)**level / mp.factorial(level)


def wkb_action(g, E=0.5):
    """Integrate √(2(V−E)) between the inner turning points for 0 ≤ E ≤ V₀."""
    g = _coupling(g)
    E = mp.mpf(E)
    barrier_fraction = 32 * g * E
    if not mp.isfinite(E) or not 0 <= barrier_fraction <= 1:
        raise ValueError("E must lie between the well minimum and the barrier height")
    a_squared = 1 / (4 * g)
    turning_offset = mp.sqrt(barrier_fraction)
    inner_squared = a_squared * (1 - barrier_fraction) / (1 + turning_offset)
    outer_squared = a_squared * (1 + turning_offset)

    # Set x = a′t and factor 2(V−E) to avoid cancellation at t=1.
    def integrand(t):
        t_squared = t**2
        return mp.sqrt((1 - t_squared) * (outer_squared - inner_squared * t_squared))

    return 2 * mp.sqrt(g) * inner_squared * mp.quad(integrand, [0, mp.mpf("0.5"), 1])


def delta_ll(g):
    """(1/π)·exp(−wkb_action(g))."""
    return mp.exp(-wkb_action(g)) / mp.pi


def delta_garg_wkb(g):
    """(1/√(eπ))·exp(−wkb_action(g))  [Garg 1.1]."""
    return mp.exp(-wkb_action(g)) / mp.sqrt(mp.e * mp.pi)


def garg_A_quartic_numeric():
    """∫_0^a[ω/√(2V)−1/(a−x)]dx → ln 2."""
    # Cancel the two singular terms analytically, then rescale x = at.
    return mp.quad(lambda t: 1 / (1 + t), [0, 1])


def delta_garg_closed(g):
    """Garg 1.4: 2(a_w²/π)^{1/2}e^{A}e^{−S0}, a_w = half well separation = 1/(2√g)."""
    g = _coupling(g)
    a_w = 1 / (2 * mp.sqrt(g))
    return 2 * a_w * mp.exp(mp.log(2) - 1 / (6 * g)) / mp.sqrt(mp.pi)
