import numpy as np
from solver.isentropic import P_ratio, mach_from_area 
from solver.nozzle import p_abs_Pa


def normal_shock(M_1, gamma = 1.4):
    if M_1 < 1:
        raise ValueError("M_1 must be at least 1 for a shock to exist")
    
    M2 = np.sqrt((1 + ((gamma - 1) / 2) * M_1 ** 2) / (gamma * M_1 ** 2 - (gamma - 1) / 2))
    p2_p1 = 1 + ((2 * gamma) / (gamma + 1)) * ((M_1 **2) - 1)
    rho2_rho1 = ((gamma + 1) * M_1 ** 2) / (2 + (gamma - 1) * M_1 ** 2)
    T2_T1 = (p2_p1 / rho2_rho1)
    p02_p01 = ((rho2_rho1) ** (gamma / (gamma - 1))) * ((gamma + 1) / ((2 * gamma * M_1 ** 2) - (gamma - 1))) ** (1 / (gamma - 1))
    return {"M2": M2, "P2/P1": p2_p1, "Rho2/Rho1": rho2_rho1, "T2/T1": T2_T1, "P02/P01": p02_p01}


def regime_boundaries(ER, gamma = 1.4):
    M_sub = mach_from_area(ER, False, gamma)
    M_sup = mach_from_area(ER, True, gamma)

    choking = P_ratio(M_sub, gamma)

    design = P_ratio(M_sup, gamma)

    shock_at_exit = design * normal_shock(M_sup, gamma)["P2/P1"]

    return {"choking": choking, "shock_at_exit": shock_at_exit, "design": design}
    
def classify_regime(p0, pa, ER, gamma = 1.4, tol = 0.05):
    ratio = pa / p0
    b = regime_boundaries(ER, gamma)
    if ratio > b["choking"]: 
        return "subsonic"
    elif ratio > b["shock_at_exit"]:
        return "shock_in_nozzle"
    elif abs(ratio / b["design"] - 1) <= tol:
        return "matched"
    elif ratio > b["design"]:
        return "over_expanded"
    else: 
        return "under_expanded"
        
def separation_point(p0, pa, ER, gamma = 1.4, n = 500, criterion = 0.4):
    if ER < 1:
        raise ValueError("ER must be at least 1")
    if pa <=0 or p0 <= 0:
        raise ValueError("p0 and pa must be positive")
    AR = np.linspace(1, ER, n)
    M = np.array([mach_from_area(a, True, gamma) for a in AR])
    p_wall = p0 * P_ratio(M, gamma)
    below = np.where(p_wall < criterion * pa)[0]
    if len(below) == 0:
        return None
    return AR[below[0]]



if __name__ == "__main__":
    result = normal_shock(2)
    for name, value in result.items():
        print(f"{name}: {value:.4f}")
    print(regime_boundaries(1.6))
    print(separation_point(p_abs_Pa(80), p_abs_Pa(0), 3.5))
    print(separation_point(p_abs_Pa(80), p_abs_Pa(0), 1.6))