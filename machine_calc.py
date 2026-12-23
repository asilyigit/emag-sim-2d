# ⚡ EMagSim 2D — Interactive Electrical Machine Design & Simulation Game

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Status: Early Development](https://img.shields.io/badge/Status-Early%20Development-orange.svg)
![Field: Electrical Engineering](https://img.shields.io/badge/Field-Electrical%20Engineering-green.svg)

**EMagSim 2D** is an open-source, interactive 2D educational game and simulation toolkit designed for electrical engineering students, educators, and hobbyists. It bridges the gap between overly abstract textbooks and heavy commercial CAD/FEA software by turning **electrical machine design** and **core circuit theory** into an intuitive, visual experience.

---

## 🎯 Why This Project?
Commercial simulation tools (e.g., ANSYS Maxwell, MATLAB/Simulink) are powerful but expensive and steep to learn for beginners. Students often memorize formulas for magnetic flux, reluctance, and transformer efficiency without truly *seeing* how changing a physical parameter affects the machine.

EMagSim 2D aims to solve this by letting users:
- Visually design basic 2D magnetic cores, windings, and air gaps.
- Observe real-time approximations of magnetic flux ($\Phi$), reluctance ($\mathcal{R}$), and core losses.
- Progress through gamified engineering challenges (e.g., *"Design a 220V/12V transformer with >92% efficiency under a given weight limit"*).

---

## 🛠️ Planned Tech Stack
- **Core Logic & Physics:** Python (initial prototype) / Godot (GDScript) or Web Canvas (JS) for interactive 2D rendering.
- **Engineering Validation:** Cross-checked against analytical textbook models, LTspice, and PSIM simulations.

---

## 🗺️ Roadmap
- [x] Initial Game Design Document (GDD) & core physics equations draft.
- [x] Basic Python analytical module for magnetic circuit calculations (`machine_calc.py`).
- [ ] Interactive 2D GUI for core geometry and winding placement.
- [ ] Dynamic visualization of magnetic flux lines and saturation warnings.
- [ ] Level-based engineering challenge mode (Transformers & DC Machines).
- [ ] Community contribution guidelines and documentation.

---

## 🚀 Quick Start (Current Prototype)
You can run the initial analytical calculator right now using Python 3:

```bash
git clone [https://github.com/asilyigit/emag-sim-2d.git](https://github.com/asilyigit/emag-sim-2d.git)
cd emag-sim-2d
python machine_calc.py
def calculate_single_phase_transformer(
    power_va: float,
    v_primary: float,
    v_secondary: float,
    frequency_hz: float = 50.0,
    max_flux_density_t: float = 1.2,
    core_loss_w: float = 15.0,
    copper_loss_w: float = 25.0,
):
    """
    Calculate basic single-phase transformer design parameters:
    core area estimate, EMF per turn, turns ratio, primary/secondary turns,
    and full-load efficiency.
    """
    if power_va <= 0 or v_primary <= 0 or v_secondary <= 0 or frequency_hz <= 0:
        raise ValueError("Power, voltages, and frequency must be positive.")

    # Approximate net iron core cross-sectional area (empirical rule: A_i ~ k * sqrt(S))
    k_factor = 1.15  # Typical empirical constant for small single-phase cores
    core_area_cm2 = k_factor * math.sqrt(power_va)
    core_area_m2 = core_area_cm2 * 1e-4

    # EMF per turn: E_t = 4.44 * f * B_max * A_i
    emf_per_turn = 4.44 * frequency_hz * max_flux_density_t * core_area_m2

    # Required turns (rounded to nearest integer)
    turns_primary = max(1, round(v_primary / emf_per_turn))
    turns_secondary = max(1, round(v_secondary / emf_per_turn))
    turns_ratio = turns_primary / turns_secondary

    # Rated currents (ideal approximation)
    i_primary = power_va / v_primary
    i_secondary = power_va / v_secondary

    # Efficiency at full load (unity power factor)
    total_loss_w = core_loss_w + copper_loss_w
    efficiency_pct = (power_va / (power_va + total_loss_w)) * 100.0

    return {
        "Rated Power (VA)": round(power_va, 2),
        "Core Area Est. (cm2)": round(core_area_cm2, 2),
        "EMF per Turn (V/turn)": round(emf_per_turn, 4),
        "Primary Turns (N1)": turns_primary,
        "Secondary Turns (N2)": turns_secondary,
        "Turns Ratio (N1/N2)": round(turns_ratio, 3),
        "Primary Current (A)": round(i_primary, 3),
        "Secondary Current (A)": round(i_secondary, 3),
        "Full-Load Efficiency (%)": round(efficiency_pct, 2),
    }
