from solver.nozzle import thrust_performance, exit_conditions, m_dot, circle_area_m2, p_abs_Pa
from solver.reports import print_summary

# inputs
p0_psig = 80
T0 = 293          # K
d_throat_mm = 3.0
ER = 1.6

# solve
p0 = p_abs_Pa(p0_psig)
exit_state = exit_conditions(p0, T0, ER)
perf = thrust_performance(p0, T0, d_throat_mm, ER)
mfr = m_dot(p0, circle_area_m2(d_throat_mm), T0)   # or perf["mfr"] if yours returns it

# report
print_summary(p0_psig, T0, d_throat_mm, ER, exit_state, perf, mfr, p_abs_Pa(0))