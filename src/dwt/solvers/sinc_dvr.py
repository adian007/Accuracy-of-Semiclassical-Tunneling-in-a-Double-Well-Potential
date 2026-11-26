def kinetic_matrix(n: int, dx: float, mass=1.0, hbar=1.0) -> "ndarray":
    """Colbert–Miller T_ij (docs/methods.md)."""
    raise NotImplementedError


def lowest_levels(pot, n_levels, L, n) -> "ndarray":
    """Full-grid DVR on [−L,L]; eigh; ascending."""
    raise NotImplementedError


def lowest_pair(pot, *, rtol=1e-12, return_info=False):
    """Parity-split half-line problems; auto-increase L,n until E changes < rtol·|E| on two refinements.
    Returns (E_even, E_odd) [, info{L,n,history}]."""
    raise NotImplementedError
