import pytest
from solver.nozzle import p_abs_Pa, m_dot, circle_area_m2, exit_conditions, thrust_performance, divergence_loss

def test_p_abs_Pa_80():
    assert p_abs_Pa(80) == pytest.approx(640500, rel=1e-3)
    
def test_p_abs_Pa_0():
    assert p_abs_Pa(0) == pytest.approx(88900, rel=1e-3)

def test_circle_area_m2_3():
    assert circle_area_m2(3) == pytest.approx(7.068583470577034e-06, rel=1e-3)

def test_m_dot():
    assert m_dot(p_abs_Pa(80), circle_area_m2(3), 293) == pytest.approx(0.010513, rel=1e-3)

def test_m_dot_double_pressure():
    assert m_dot(2 * p_abs_Pa(80), circle_area_m2(3), 293) == pytest.approx(2 * m_dot(p_abs_Pa(80), circle_area_m2(3), 293), rel=1e-9)

def test_m_dot_Cd_09():
    assert m_dot(p_abs_Pa(80), circle_area_m2(3), 293, Cd = 0.9) == pytest.approx(0.9 * m_dot(p_abs_Pa(80), circle_area_m2(3), 293), rel=1e-9)

def test_exit_conditions():
    assert exit_conditions(p_abs_Pa(80), 293, 1.6) == pytest.approx({'M_exit': 1.935, 'P_exit': 9.052e+04, 'T_exit': 167.5, 'v_exit': 510.6}, rel=1e-3)

def test_thrust_performance():
    assert thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 0) == pytest.approx({'F': 5.386, 'Isp': 52.24, 'Cf': 1.189}, rel=1e-3)

def test_thrust_performance_alpha_15():
    assert thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 15) == pytest.approx({'F': 5.294, 'Isp': 51.35, 'Cf': 1.169}, rel=1e-3)

def test_thrust_independent_of_T0():
    assert thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 15)["F"] == pytest.approx(thrust_performance(p_abs_Pa(80), 400, 3, 1.6, alpha_deg = 15)["F"], rel=1e-9)

def test_isp_double_throat():
    assert thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 15, Cd = 1.0)["Isp"] == pytest.approx(thrust_performance(p_abs_Pa(80), 293, 6, 1.6, alpha_deg = 15, Cd = 1.0)["Isp"], rel=1e-9)

def test_Isp_scales_with_sqrt_T0():
    assert thrust_performance(p_abs_Pa(80), (4 * 293), 3, 1.6, alpha_deg = 15, Cd = 1.0)["Isp"] == pytest.approx(thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 15, Cd = 1.0)["Isp"] * 2, rel=1e-9)

def test_Cf_independent_of_TD():
    cold = thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 15, Cd = 1.0)
    hot = thrust_performance(p_abs_Pa(80), 400, 3, 1.6, alpha_deg = 15, Cd = 1.0)
    assert cold["Cf"] == pytest.approx(hot["Cf"], rel=1e-9)

def test_Cf_independent_of_D():
    small = thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 15, Cd = 1.0)
    large = thrust_performance(p_abs_Pa(80), 293, 6, 1.6, alpha_deg = 15, Cd = 1.0)
    assert small["Cf"] == pytest.approx(large["Cf"], rel=1e-9)

def test_F_quadruples_with_throat_diameter():
    small = thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 15, Cd = 1.0)
    large = thrust_performance(p_abs_Pa(80), 293, 6, 1.6, alpha_deg = 15, Cd = 1.0)
    assert large["F"] == pytest.approx(4 * small["F"], rel = 1e-9)

def test_F_decreases_with_divergence_angle():
    real = thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 15, Cd = 1.0)
    ideal = thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 0, Cd = 1.0)
    assert real["F"] < ideal["F"]

def test_F_linear_in_pressure():
    low = thrust_performance(p_abs_Pa(40), 293, 3, 1.6, alpha_deg= 15, Cd = 1.0)["F"]
    mid = thrust_performance(p_abs_Pa(60), 293, 3, 1.6, alpha_deg= 15, Cd = 1.0)["F"]
    high = thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg= 15, Cd = 1.0)["F"]
    assert high - mid == pytest.approx(mid-low, rel = 1e-9)

def test_Isp_definition():
    perf = thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg= 15, Cd = 1.0)
    mfr = m_dot(p_abs_Pa(80), circle_area_m2(3), 293)
    assert perf["Isp"] * mfr * 9.80665 == pytest.approx(perf["F"], rel = 1e-9)

def test_Cf_definition():
    perf = thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 15, Cd = 1.0)
    assert perf["Cf"] * p_abs_Pa(80) * circle_area_m2(3) == pytest.approx(perf["F"], rel = 1e-9)

def test_Isp_plausible():
    perf = thrust_performance(p_abs_Pa(80), 293, 3, 1.6, alpha_deg = 15, Cd = 1.0)
    assert 40 < perf["Isp"] < 70

def test_exit_conditions_physical():
    p0 = p_abs_Pa(80)
    ec = exit_conditions(p0, 293, 1.6)
    assert ec["M_exit"] > 1
    assert ec["P_exit"] < p0
    assert ec["T_exit"] < 293

def test_F_matched_nozzle():
    p0 = p_abs_Pa(80)
    ec = exit_conditions(p0, 293, 1.6)
    perf = thrust_performance(p0, 293, 3, 1.6, alpha_deg = 0, P_a = ec["P_exit"])
    mfr = m_dot(p0, circle_area_m2(3), 293)
    assert perf["F"] == pytest.approx(mfr * ec["v_exit"], rel = 1e-9)

@pytest.mark.parametrize("angle, expected, tol", [
    (0, 1.0, 1e-9),
    (15, 0.98296, 1e-3),
    (90, 0.5, 1e-9),
])
def test_divergence_loss(angle, expected, tol):
    assert divergence_loss(angle) == pytest.approx(expected, rel = tol)