# Cold-Gas-Nozzle

Python solver for a cold-gas converging-diverging nozzle. Computes isentropic flow properties, thrust, mass flow, shock (WIP) from chamber conditions and geometry. Planned: CAD model, CFD comparison, and a manufactured nozzle to validate against the solver.

# What it computes

-Throat and exit area from 
-Exit mach number from the area-Mach relation
-Static pressure, temperature, and density along the nozzle
-Exit velocity, mass flow rate, thrust, Isp

# Assumptions

-Quasi-1D, steady, isentropic flow
-Calorically perfect gas (gamma = [1.4], R = [296.8] for [N2])
-No friction, heat transfer, or boundary layer effects
-[Fully expanded / underexpanded: expanded]

# Usage

  pip install numpy scipy matplotLib
  python main.py

Inputs: chamber pressure, chamber temperature, throat diameter, area ratio, ambient pressure.

# Example output

<img width="640" height="480" alt="Isp_sweep" src="https://github.com/user-attachments/assets/c6b2ce26-439f-46c3-a21d-0ba2a47b10e8" />

# Validation

**Status: in progress**

- [ ] Area-Mach relation and isentropic property ratios checked against
      standard isentropic flow tables (gamma = 1.4) (planned)
- [ ] Mass flow rate and thrust compared against a textbook worked example
- [ ] Comparison against CFD results (planned)
- [ ] Comparison against measured data from a manufactured nozzle (planned)

# Roadmap

- [ ] Solver
- [ ] CAD model of nozzle
- [ ] CFD comparison
- [ ] Manufacture and test, compare to solver

## Author

Sebastian Ruiz, Aerospace Engineering, New Mexico State University
