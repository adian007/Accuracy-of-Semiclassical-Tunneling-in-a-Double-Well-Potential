import math, json, pathlib, pytest
from dwt import semiclassical as sc
GOLD = json.loads((pathlib.Path(__file__).parent / "golden" / "reference_values.json").read_text())

def test_garg_A_is_ln2():
    assert abs(sc.garg_A_quartic_numeric() - math.log(2)) < 1e-12

def test_ll_over_garg_ratio():
    g = 0.01
    assert abs(sc.delta_ll(g) / sc.delta_garg_wkb(g) - math.sqrt(math.e / math.pi)) < 1e-14

@pytest.mark.parametrize("order,expected_err,tol", [(0, 0.04450, 3e-4), (1, 0.00123, 2e-4)])
def test_loop_series_vs_oracle_g0007(order, expected_err, tol):
    dE = float(GOLD["zjj2_g0.007"]["dE"])
    err = sc.delta_instanton(g=0.007, loops=order + 1) / dE - 1
    assert abs(err - expected_err) < tol   # expected values = claim C007 (lead's arithmetic; must be reproduced)

def test_one_loop_equals_garg_closed_form():
    for g in (0.002, 0.01, 0.05):
        assert math.isclose(sc.delta_instanton(g, loops=1), sc.delta_garg_closed(g), rel_tol=1e-12)
