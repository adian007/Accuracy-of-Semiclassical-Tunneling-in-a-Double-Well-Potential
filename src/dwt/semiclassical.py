def xi(g):
    """e^{−1/(6g)}/√(πg)."""
    raise NotImplementedError


def delta_instanton(g, loops=1):
    """2ξ(g)·Σ_{k<loops} c_k g^k, c=[1,−71/12,−6299/288,−2691107/10368]."""
    raise NotImplementedError


def wkb_action(g, E=0.5):
    """∫_{−a′}^{a′}√(2(V−E))dx between inner turning points, mp.quad with endpoint splitting."""
    raise NotImplementedError


def delta_ll(g):
    """(1/π)·exp(−wkb_action(g))."""
    raise NotImplementedError


def delta_garg_wkb(g):
    """(1/√(eπ))·exp(−wkb_action(g))  [Garg 1.1]."""
    raise NotImplementedError


def garg_A_quartic_numeric():
    """∫_0^a[ω/√(2V)−1/(a−x)]dx → ln 2."""
    raise NotImplementedError


def delta_garg_closed(g):
    """Garg 1.4: 2(a_w²/π)^{1/2}e^{A}e^{−S0}, a_w = half well separation = 1/(2√g)."""
    raise NotImplementedError
