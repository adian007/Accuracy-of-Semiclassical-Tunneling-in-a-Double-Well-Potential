import json, pathlib, mpmath as mp, numpy as np, pytest
from dwt.potentials import harmonic, zj_double_well
from dwt.solvers.sinc_dvr import lowest_levels, lowest_pair
from dwt.precision import mp_lowest_pair

GOLD = json.loads((pathlib.Path(__file__).parent / "golden" / "reference_values.json").read_text())

def test_harmonic_oscillator():
    E = lowest_levels(harmonic(), n_levels=6, L=12.0, n=401)
    assert np.allclose(E, np.arange(6) + 0.5, atol=1e-12, rtol=0)

@pytest.mark.parametrize("key,rtol", [("zjj2_g0.007", 1e-6), ("zjj2_g0.01", 1e-6)])
def test_zjj_float64(key, rtol):
    r = GOLD[key]; g = float(r["g"])
    e_even, e_odd = lowest_pair(zj_double_well(g))   # solver chooses converged L, n internally and reports them
    assert abs(e_even - float(r["E_plus"])) < 1e-12
    dE = e_odd - e_even
    assert abs(dE / (float(r["E_minus"]) - float(r["E_plus"])) - 1) < rtol

def test_zjj_low_barrier():
    r = GOLD["zjj1_g0.08"]; e_even, e_odd = lowest_pair(zj_double_well(0.08))
    assert abs(e_even - float(r["E_plus"])) < 2e-10 and abs(e_odd - float(r["E_minus"])) < 2e-10

@pytest.mark.slow
def test_zjj_g0005_high_precision():
    r = GOLD["zjj2_g0.005"]; mp.mp.dps = 50
    e_even, e_odd = mp_lowest_pair(mp.mpf("0.005"))
    assert abs((e_odd - e_even) / mp.mpf(r["dE"]) - 1) < mp.mpf("1e-8")

def test_parity_symmetric_limit():
    e_even, e_odd = lowest_pair(zj_double_well(0.03))
    assert e_odd > e_even  # odd level above even; no level crossing in symmetric well
