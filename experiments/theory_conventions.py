"""Reproduce the T002 action, prefactor and one-instanton checks."""

import json
import platform
import subprocess
from datetime import UTC, datetime
from fractions import Fraction
from pathlib import Path

import mpmath
import numpy


def check_conventions(mp):
    half = Fraction(1, 2)
    # ZJJ1 Eqs. (2.24a–b) and (2.25): E_pert = 1/2 + energy_linear*g.
    energy_linear = -(3 * half**2 + Fraction(1, 4))
    b_linear = 6 * half
    b_quadratic = 6 * energy_linear + 105 * half**2 + Fraction(25, 4)
    a_linear = 17 * half**2 + Fraction(19, 12)
    a_quadratic = 34 * half * energy_linear + 227 * half**3 + Fraction(187, 4) * half
    # The splitting prefactor is exp(-A_regular/2) / dB_dE at E_pert.
    c1 = -a_linear / 2 - b_linear
    c2 = -a_quadratic / 2 + a_linear**2 / 8 + b_linear**2 - b_quadratic + a_linear * b_linear / 2
    b1, b2 = c1 / 6, c2 / 36
    ws94 = sum(-Fraction(p, q) for p, q in ((97, 1680), (53, 1260), (39, 560), (49, 60)))
    assert (c1, c2) == (-Fraction(71, 12), -Fraction(6299, 288))
    assert b1 == ws94

    g = mp.mpf("0.007")
    hbar, mass, omega = mp.one, mp.one, mp.one
    a = 1 / (2 * mp.sqrt(g))
    lam = mass * omega**2 / (8 * a**2)
    barrier = lam * a**4
    action = mp.quad(lambda x: mp.sqrt(2 * mass * lam) * (a**2 - x**2), [-a, a])
    assert mp.almosteq(action, mass**2 * omega**3 / (12 * lam))
    assert mp.almosteq(action * omega, 16 * barrier / 3)
    assert mp.almosteq(action / hbar, 1 / (6 * g))
    garg_a = mp.quad(lambda x: 1 / (a + x), [0, a])
    assert mp.almosteq(garg_a, mp.log(2))
    garg = 2 * hbar * omega * mp.sqrt(mass * omega * a**2 / (mp.pi * hbar))
    garg *= mp.exp(garg_a - action / hbar)
    xi = mp.exp(-1 / (6 * g)) / mp.sqrt(mp.pi * g)
    assert mp.almosteq(garg / (hbar * omega), 2 * xi)

    ratio = mp.sqrt(mp.e * mp.pi) / mp.pi
    est15 = mp.mpf("-0.6075425")
    b2_decimal = mp.mpf(b2.numerator) / b2.denominator
    return {
        "C001": {"action_over_hbar": mp.nstr(action, 18), "barrier_over_hbar_omega": mp.nstr(barrier, 18)},
        "C002": {"garg_over_hbar_omega": mp.nstr(garg / (hbar * omega), 18), "two_xi": mp.nstr(2 * xi, 18)},
        "C003": {"coefficient_g": str(c1), "coefficient_inverse_action": str(b1), "ws94_diagram_sum": str(ws94)},
        "C004": {"coefficient_g_squared": str(c2), "coefficient_inverse_action_squared": str(b2),
                 "est15_absolute_difference": mp.nstr(abs(b2_decimal - est15), 18)},
        "C005": {"prefactor_ratio": mp.nstr(ratio, 18), "limiting_relative_error": mp.nstr(ratio - 1, 18)},
        "C006": {"garg_A": mp.nstr(garg_a, 18), "absolute_error": mp.nstr(abs(garg_a - mp.log(2)), 18)},
    }


def main():
    root = Path(__file__).resolve().parents[1]
    mp = mpmath.mp
    with mp.workdps(60):
        claims = check_conventions(mp)
    result = {
        "metadata": {
            "git_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "includes_uncommitted_changes": True,
            "timestamp_utc": datetime.now(UTC).isoformat(),
            "python": platform.python_version(),
            "numpy": numpy.__version__,
            "mpmath": mpmath.__version__,
            "params": {"g": "0.007", "dps": 60},
            "method": "Exact rational series algebra and high-precision quadrature",
        },
        "claims": claims,
    }
    output = root / "results" / "processed" / "theory_conventions.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
