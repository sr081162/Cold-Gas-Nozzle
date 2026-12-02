# Cold-Gas-Nozzle

Python solver for a cold-gas converging-diverging nozzle. Computes isentropic flow properties, thrust, mass flow, normal shock relations from chamber conditions and geometry. Planned: Method of Characteristics contour design, CAD model, CFD comparison, and a manufactured nozzle to validate against the solver.

## What it computes

- Throat and exit area from throat diameter and area ratio
- Exit mach number from the area-Mach relation
- Exit pressure, temperature, and velocity
- Mass flow rate, thrust, thrust coefficient, and Isp

## Assumptions

- Quasi-1D, steady, isentropic flow
- Calorically perfect gas (gamma = 1.4, R = 296.8 for N2)
- No friction, heat transfer, or boundary layer effects
- Attached flow assumed; separation is not modeled (the report flags likely separation using the Summerfield rule, pe/pa <  ~0.4)

## Usage

```bash
pip install -r requirements.txt
python main.py
```

Inputs: chamber pressure, chamber temperature, throat diameter, area ratio, ambient pressure.

## Example output
```
Chamber pressure    80 psig
Chamber temp        293 K
Throat diameter     3.0 mm
Area ratio          1.60
Exit Mach           1.94
Exit pressure       90.5 kPa
Exit temperature    168 K
Exit velocity       511 m/s
Mass flow           10.51 g/s
Thrust              5.29 N
Isp                 51.4 s
Thrust coefficient  1.169
Flow state          near perfectly expanded (pe/pa = 1.02)
```

<img width="640" height="480" alt="Isp_sweep" src="https://github.com/user-attachments/assets/c6b2ce26-439f-46c3-a21d-0ba2a47b10e8" />

*Isp vs. supply pressure for two nozzles (ER = 1.6 and 3.5), N2 at 293 K, 3 mm throat.*

## Validation

**Status: in progress**

- [x] Area-Mach relation and isentropic property ratios checked against standard isentropic flow tables (gamma = 1.4)
- [x] Normal shock relations tested against known values and limiting cases
- [x] Mass flow rate and thrust compared against a textbook worked example
- [ ] Comparison against CFD results (planned)
- [ ] Comparison against measured data from a manufactured nozzle (planned)

## Roadmap

- [x] Solver
- [ ] Method of Characteristics contour design
- [ ] CAD model of nozzle
- [ ] CFD comparison
- [ ] Manufacture and test, compare to solver

## Author

Sebastian Ruiz, Aerospace Engineering, New Mexico State University
