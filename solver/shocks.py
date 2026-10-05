import numpy as np

def normal_shock(M_1, gamma = 1.4):
    if M_1 < 1:
        raise ValueError("M_1 must be at least 1 for a shock to exist")
    
    M2 = np.sqrt((1 + ((gamma - 1) / 2) * M_1 ** 2) / (gamma * M_1 ** 2 - (gamma - 1) / 2))
    p2_p1 = 1 + ((2 * gamma) / (gamma + 1)) * ((M_1 **2) - 1)
    rho2_rho1 = ((gamma + 1) * M_1 ** 2) / (2 + (gamma - 1) * M_1 ** 2)
    T2_T1 = (p2_p1 / rho2_rho1)
    p02_p01 = ((rho2_rho1) ** (gamma / (gamma - 1))) * ((gamma + 1) / ((2 * gamma * M_1 ** 2) - (gamma - 1))) ** (1 / (gamma - 1))
    return {"M2": M2, "P2/P1": p2_p1, "Rho2/Rho1": rho2_rho1, "T2/T1": T2_T1, "P02/P01": p02_p01}






if __name__ == "__main__":
    result = normal_shock(2)
    for name, value in result.items():
        print(f"{name}: {value:.4f}")