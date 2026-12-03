# Cold-Gas-Nozzle

Python solver for a cold-gas converging-diverging nozzle. Computes isentropic flow properties, thrust, mass flow, normal shock relations, shock regimes, and separation from chamber conditions and geometry. Planned: Method of Characteristics contour design, CAD model, CFD comparison, and a manufactured nozzle to validate against the solver.

## What it computes

- Throat and exit area from throat diameter and area ratio
- Exit Mach number from the area-Mach relation
- Exit pressure, temperature, and velocity
- Mass flow rate, thrust, thrust coefficient, and Isp
- Regime boundaries (choking, shock-at-exit, and design pressure ratios) for a given area ratio
- Flow regime classification (subsonic, shock in nozzle, over-expanded, matched, under-expanded)
- Flow separation estimate using the Summerfield criterion (wall pressure < 0.4 × ambient)

## Assumptions

- Quasi-1D, steady, isentropic flow
- Calorically perfect gas (gamma = 1.4, R = 296.8 for N₂)
- No friction, heat transfer, or boundary layer effects
- Attached flow assumed in the thrust calculation. Separation is predicted with the Summerfield criterion but not yet fed back into thrust.

## Usage

```bash
pip install -r requirements.txt
python main.py
```

Inputs: chamber pressure, chamber temperature, throat diameter, area ratio, ambient pressure.

## Example output

**Nozzle A** (ER = 1.6, 80 psig, 3 mm throat, N₂ at 293 K)
```
Chamber pressure          80 psig
Chamber temp              293 K
Throat diameter           3.0 mm
Area ratio                1.60
Exit Mach                 1.94
Exit pressure             90.5 kPa
Exit temperature          168 K
Exit velocity             511 m/s
Mass flow                 10.51 g/s
Thrust                    5.29 N
Isp                       51.4 s
Thrust coefficient        1.169
Flow regime               matched
Exit pressure / ambient   1.02
Separation                none
```

**Nozzle B** (ER = 3.5, 80 psig, 3 mm throat, N₂ at 293 K)
```
Chamber pressure          80 psig
Chamber temp              293 K
Throat diameter           3.0 mm
Area ratio                3.50
Exit Mach                 2.80
Exit pressure             23.6 kPa
Exit temperature          114 K
Exit velocity             610 m/s
Mass flow                 10.51 g/s
Thrust                    4.68 N 
Isp                       45.4 s
Thrust coefficient        1.034
Flow regime               over_expanded
Exit pressure / ambient   0.27
Separation                at A/A* = 2.72
```

(Thrust shown assumes attached flow, which does not hold here since separation is predicted.)

![Specific impulse vs. supply pressure](plots/Isp_sweep.png)

*Isp vs. supply pressure for two nozzles (ER = 1.6 and 3.5), N₂ at 293 K, 3 mm throat. Dashed lines mark where separation is predicted and the attached-flow model is invalid.*

![Thrust vs. supply pressure](plots/thrust_sweep.png)

*Thrust vs. supply pressure for two nozzles (ER = 1.6 and 3.5), N₂ at 293 K, 3 mm throat. Thrust rises roughly linearly with pressure because choked mass flow scales with p₀. Nozzle B produces less thrust at every pressure because it's over-expanded across the sweep. Dashed lines mark where separation is predicted and the attached-flow model is invalid.*

## Validation

**Status: in progress**

- [x] Area-Mach relation and isentropic property ratios checked against standard isentropic flow tables (gamma = 1.4)
- [x] Normal shock relations tested against known values and limiting cases
- [ ] Mass flow rate and thrust compared against a textbook worked example
- [x] Regime boundaries checked against textbook values and the critical pressure ratio at ER = 1
- [x] Separation point checked against the analytical inversion of the isentropic pressure relation
- [ ] Comparison against CFD results (planned)
- [ ] Comparison against measured data from a manufactured nozzle (planned)

## Roadmap

- [x] Solver
- [ ] Shock-location solver (shock inside the nozzle)
- [ ] Method of Characteristics contour design
- [ ] CAD model of nozzle
- [ ] CFD comparison
- [ ] Manufacture and test, compare to solver

## Author

Sebastian Ruiz, Aerospace Engineering, New Mexico State University
