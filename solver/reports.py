def flow_state(p_exit, p_ambient):
    """Rough nozzle flow state from exit/ambient pressure ratio.
    Summerfield rule of thumb: separation likely when pe/pa < ~0.4."""
    ratio = p_exit / p_ambient
    if ratio < 0.4:
        state = "over-expanded, separation likely"
    elif ratio < 0.95:
        state = "over-expanded (attached)"
    elif ratio <= 1.05:
        state = "near perfectly expanded"
    else:
        state = "under-expanded"
    return ratio, state


def print_summary(p0_psig, T0, d_throat_mm, ER, exit_state, perf, mfr, p_ambient, regime, sep, loc):
    ratio = exit_state["P_exit"] / p_ambient
    rows = [
        ("Chamber pressure", f"{p0_psig:.0f} psig"),
        ("Chamber temp", f"{T0:.0f} K"),
        ("Throat diameter", f"{d_throat_mm:.1f} mm"),
        ("Area ratio", f"{ER:.2f}"),
        ("Exit Mach", f"{exit_state['M_exit']:.2f}"),
        ("Exit pressure", f"{exit_state['P_exit'] / 1000:.1f} kPa"),
        ("Exit temperature", f"{exit_state['T_exit']:.0f} K"),
        ("Exit velocity", f"{exit_state['v_exit']:.0f} m/s"),
        ("Mass flow", f"{mfr * 1000:.2f} g/s"),
        ("Thrust", f"{perf['F']:.2f} N"),
        ("Isp", f"{perf['Isp']:.1f} s"),
        ("Thrust coefficient", f"{perf['Cf']:.3f}"),
        ("Flow regime", regime),
        ("Exit pressure / ambient ", f"{ratio:.2f}"),
        ("Separation", "none" if sep is None else f"at A/A* = {sep:.2f}"),
        ("Shock location", "none" if loc is None else f"at A/A* = {loc:.2f}")]
    for label, value in rows:
        print(f"{label:<26}{value}")