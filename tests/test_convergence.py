"""Accuracy-scan convergence and fixed-energy domain checks."""

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import pytest

from experiments.run_scan import compute_point, evaluate_approximations, load_config


GOLDEN = Path(__file__).with_name("golden") / "reference_values.json"
WKB = ("ll", "garg_wkb")


def test_scan_schema_and_serialization():
    point = compute_point(Fraction(2), load_config())
    assert json.loads(json.dumps(point, allow_nan=False)) == point
    assert point["S0_exact"] == "2"
    assert point["reference"]["status"] == "converged"
    assert float(point["reference"]["gap"]) > 0
    assert 0 <= point["reference"]["relative_uncertainty"] <= 1e-6
    assert len(point["reference"]["history"]) >= 3
    assert set(point["approximations"]) == {
        "ll", "garg_wkb", "garg_closed", "instanton_1", "instanton_2", "instanton_3"
    }


def test_scan_wkb_domain_boundary():
    boundary = Fraction(8, 3)
    offset = Fraction(1, 10**9)
    below = evaluate_approximations(boundary - offset, "0.25")
    at_boundary = evaluate_approximations(boundary, "0.25")
    above = evaluate_approximations(boundary + offset, "0.25")
    for key in WKB:
        assert below[key]["status"] == "out_of_domain"
        assert below[key]["gap"] is None
        assert below[key]["relative_error"] is None
        assert below[key]["reason"]
        assert at_boundary[key]["status"] == above[key]["status"] == "ok"
    assert below["instanton_1"]["status"] == "ok"


@pytest.mark.parametrize(
    ("coupling", "rtol"),
    [
        pytest.param("0.007", "1e-6"),
        pytest.param("0.005", "1e-8"),
    ],
)
def test_scan_reproduces_frozen_split(coupling, rtol):
    target = json.loads(GOLDEN.read_text(encoding="utf-8"))[f"zjj2_g{coupling}"]
    point = compute_point(1 / (6 * Fraction(coupling)), load_config())
    assert point["reference"]["status"] == "converged"
    with mp.workdps(40):
        assert abs(mp.mpf(point["reference"]["gap"]) / mp.mpf(target["dE"]) - 1) < mp.mpf(rtol)
