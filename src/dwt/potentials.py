from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from math import isfinite

from numpy.typing import NDArray

Potential = Callable[[NDArray], NDArray]


@dataclass(frozen=True)
class _ZJDoubleWell:
    a: float

    @property
    def x_min(self) -> tuple[float, float]:
        return -self.a, self.a

    @property
    def omega(self) -> float:
        return 1.0

    def __call__(self, y: NDArray) -> NDArray:
        return ((y - self.a) * (y + self.a))**2 / (8 * self.a**2)


def harmonic() -> "Potential":
    """V(x)=x²/2, m=ħ=1."""
    def potential(x: NDArray) -> NDArray:
        return x**2 / 2

    return potential


def zj_double_well(g: float|"mpf") -> "Potential":
    """Symmetric form V(y)=(1/(8a²))(y²−a²)², a=1/(2√g); same spectrum as ZJ x²(1−√g x)²/2. Exposes .x_min=±a, .omega=1."""
    if g <= 0:
        raise ValueError("g must be positive")
    return _ZJDoubleWell(1 / (2 * g**0.5))


def lambda_double_well(lam, eta) -> "Potential":
    """λ(x²−η²)², m=1; .omega=√(8λη²), .S0=ω³/(12λ)."""
    raise NotImplementedError


def tilted(base, F) -> "Potential":
    """V(x)+F·x (extension M5)."""
    if not isfinite(F):
        raise ValueError("The tilt must be finite")

    def potential(x: NDArray) -> NDArray:
        return base(x) + F * x

    return potential
