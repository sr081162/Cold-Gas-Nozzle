import sys

from solver.nozzle import thrust_performance, exit_conditions, m_dot, circle_area_m2, p_abs_Pa
from solver.reports import print_summary
from solver.shocks import classify_regime, separation_point, shock_location

# inputs
p0_psig = 80
T0 = 293          # K
d_throat_mm = 3.0
ER = 3.5
ER = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6


# solve
p0 = p_abs_Pa(p0_psig)
exit_state = exit_conditions(p0, T0, ER)
perf = thrust_performance(p0, T0, d_throat_mm, ER)
mfr = m_dot(p0, circle_area_m2(d_throat_mm), T0)   # or perf["mfr"] if yours returns it
pa = p_abs_Pa(0)
regime = classify_regime(p0, pa, ER)
sep = separation_point(p0, pa, ER)
loc = shock_location(p0, pa, ER) if regime == "shock_in_nozzle" else None

# report
print_summary(p0_psig, T0, d_throat_mm, ER, exit_state, perf, mfr, pa, regime, sep, loc)