import pytest

from solver.shocks import normal_shock
from solver.isentropic import P_ratio


def test_normal_shock_mach_2():
    expected = {"M2": 0.5774, "P2/P1": 4.5000, "Rho2/Rho1": 2.6667, "T2/T1": 1.6875, "P02/P01": 0.7209}
    assert normal_shock(2.0) == pytest.approx(expected, rel=1e-3)

def test_normal_shock_mach_1():
    expected = {"M2": 1.0, "P2/P1": 1.0, "Rho2/Rho1": 1.0, "T2/T1": 1.0, "P02/P01": 1.0}
    assert normal_shock(1.0) == pytest.approx(expected, rel=1e-9)

def test_M2_subsonic():
    for M1 in [1.5, 2, 3, 5]:
        assert normal_shock(M1)["M2"] < 1

def test_p2_p1_rises_across_shock():
    for M1 in [1.5, 2, 3, 5]:
        assert normal_shock(M1)["P2/P1"] > 1

def test_P02_P01_loss():
    for M1 in [1.5, 2, 3, 5]:
        assert normal_shock(M1)["P02/P01"] < 1

def test_normal_shock_matches_isentropic_route():
    M1 = 2
    s = normal_shock(M1)
    assert s["P02/P01"] == pytest.approx(s["P2/P1"] * P_ratio(M1) / P_ratio(s["M2"]), rel=1e-9)

def test_normal_shock_subsonic_input_raises():
    with pytest.raises(ValueError):
        normal_shock(0.8)

def test_normal_shock_large_mach():
    assert normal_shock(100)["M2"] == pytest.approx(0.378, rel=1e-3)

def test_normal_shock_gamma():
    assert normal_shock(2.0, 1.67)["M2"] == pytest.approx(0.6073, rel=1e-3)