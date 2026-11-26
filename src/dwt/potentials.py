from __future__ import annotations


def harmonic() -> "Potential":
    """V(x)=x²/2, m=ħ=1."""
    raise NotImplementedError


def zj_double_well(g: float|"mpf") -> "Potential":
    """Symmetric form V(y)=(1/(8a²))(y²−a²)², a=1/(2√g); same spectrum as ZJ x²(1−√g x)²/2. Exposes .x_min=±a, .omega=1."""
    raise NotImplementedError


def lambda_double_well(lam, eta) -> "Potential":
    """λ(x²−η²)², m=1; .omega=√(8λη²), .S0=ω³/(12λ)."""
    raise NotImplementedError


def tilted(base, F) -> "Potential":
    """V(x)+F·x (extension M5)."""
    raise NotImplementedError
