import os
import numpy as np
import matplotlib.pyplot as plt
from solver.nozzle import thrust_performance, p_abs_Pa
from solver.shocks import separation_point

T0 = 293                 # K
D_THROAT_MM = 3.0
ALPHA_DEG = 15
NOZZLES = [("A", 1.6, "tab:blue"), ("B", 3.5, "tab:orange")]
OUT_DIR = "plots"

psig = np.linspace(10, 100, 46)
pa = p_abs_Pa(0)


def sweep(ER):
    """Return thrust, Isp, and a mask of pressures where the attached-flow model is valid."""
    F, Isp, valid = [], [], []
    for p in psig:
        p0 = p_abs_Pa(p)
        perf = thrust_performance(p0, T0, D_THROAT_MM, ER, alpha_deg=ALPHA_DEG)
        F.append(perf["F"])
        Isp.append(perf["Isp"])
        valid.append(separation_point(p0, pa, ER) is None)
    return np.array(F), np.array(Isp), np.array(valid)


def make_plot(results, index, ylabel, title, filename):
    fig, ax = plt.subplots()
    for name, ER, color in NOZZLES:
        y = results[name][index]
        valid = results[name][2]
        ax.plot(psig, y, color=color, ls="--")                       # full curve, dashed
        ax.plot(psig, np.where(valid, y, np.nan), color=color,
                label=f"Nozzle {name}, ER = {ER}")                   # valid part, solid
    ax.plot([], [], color="black", ls="--",
            label="dashed: separation predicted (attached-flow model invalid)")
    ax.set_xlabel("Supply Pressure (psig)")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.set_ylim(bottom=0)
    ax.grid(True)
    ax.legend(loc="lower right", fontsize=8)
    os.makedirs(OUT_DIR, exist_ok=True)
    fig.savefig(os.path.join(OUT_DIR, filename), dpi=200)


if __name__ == "__main__":
    results = {name: sweep(ER) for name, ER, _ in NOZZLES}   # (F, Isp, valid)
    make_plot(results, 1, "Specific Impulse (s)", "Specific Impulse vs. Pressure", "Isp_sweep.png")
    make_plot(results, 0, "Thrust (N)", "Thrust vs. Pressure", "thrust_sweep.png")