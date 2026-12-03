import pytest

from solver.shocks import normal_shock, regime_boundaries, classify_regime, separation_point, shock_location
from solver.isentropic import P_ratio
from solver.nozzle import p_abs_Pa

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

def test_choking_nozzle_a():
    assert regime_boundaries(1.6)["choking"] == pytest.approx(0.897, rel = 1e-3)

def test_shock_at_exit_nozzle_a():
    assert regime_boundaries(1.6)['shock_at_exit'] == pytest.approx(0.594, rel = 1e-3)

def test_design_nozzle_a():
    assert regime_boundaries(1.6)['design'] == pytest.approx(0.1413, rel = 1e-3)

@pytest.mark.parametrize("ER", [1.2, 1.6, 3.5, 6])
def test_boundaries_are_ordered(ER):
    b = regime_boundaries(ER)
    assert b["choking"] > b["shock_at_exit"] > b["design"]

@pytest.mark.parametrize("gamma", [1.4, 1.67])
def test_er_one_collapses_to_critical_ratio(gamma):
    critical = (2 / (gamma + 1)) ** (gamma / (gamma - 1))
    b = regime_boundaries(1.0, gamma)
    assert b["choking"] == pytest.approx(critical, rel = 1e-6)
    assert b["shock_at_exit"] == pytest.approx(critical, rel = 1e-6)
    assert b["design"] == pytest.approx(critical, rel = 1e-6)

@pytest.mark.parametrize("ratio, ER, expected",[
    (0.1143, 1.6, "under_expanded"),
    (0.1389, 1.6, "matched"),
    (0.392,  1.6, "over_expanded"),
    (0.75,   1.6, "shock_in_nozzle"),
    (0.95,   1.6, "subsonic"),
    (0.1389, 3.5, "over_expanded"),
])
def test_classify_regime(ratio, ER, expected):
    pa = p_abs_Pa(0)
    p0 = pa / ratio
    assert classify_regime(p0, pa, ER) == expected

@pytest.mark.parametrize("psig, ER, expected", [
    (10, 1.6, 1.274),
    (20, 1.6, 1.516),
    (80, 3.5, 2.721),
    (100, 3.5, 3.064),
    (10, 3.5, 1.274),
])
def test_separation_point_values(psig, ER, expected):
    result = separation_point(p_abs_Pa(psig), p_abs_Pa(0), ER)
    assert result == pytest.approx(expected, rel = 1e-2)

@pytest.mark.parametrize("ratio, ER, expected", [
    (0.75, 1.6, 1.298),
    (0.70, 1.6, 1.391),
    (0.60, 3.5, 1.990),
    (0.90, 3.5, 1.194),
])
def test_shock_location_values(ratio, ER, expected):
    pa = p_abs_Pa(0)
    p0 = pa / ratio
    assert shock_location(p0, pa, ER) == pytest.approx(expected, rel = 1e-3)

@pytest.mark.parametrize("ratio", [0.139, 0.95])
def test_shock_location_wrong_regime_raises(ratio):
    pa = p_abs_Pa(0)
    with pytest.raises(ValueError):
        shock_location(pa / ratio, pa, 1.6)

def test_shock_moves_towards_throat_as_pressure_rises():
    pa = p_abs_Pa(0)
    ratios = [0.65, 0.70, 0.75, 0.80, 0.85]
    locations = [shock_location(pa / r, pa, 1.6) for r in ratios]
    assert all(a > b for a, b in zip(locations, locations[1:]))

@pytest.mark.parametrize("psig, ER, expected", [
    (5, 1.6, 1.35),
    (5, 3.5, 1.61),
])
def test_shock_location_low_pressure(psig, ER, expected):
    pa = p_abs_Pa(0)
    assert shock_location(p_abs_Pa(psig), pa, ER) == pytest.approx(expected, rel = 1e-2)