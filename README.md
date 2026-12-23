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
- **Core Logic & Physics:** Python (analytical engine) & HTML5 Canvas/JavaScript (interactive 2D UI prototype).
- **Engineering Validation:** Cross-checked against analytical textbook models, LTspice, and PSIM simulations.

---

## 🗺️ Roadmap
- [x] Initial Game Design Document (GDD) & core physics equations draft.
- [x] Basic Python analytical module for magnetic circuit calculations (`machine_calc.py`).
- [x] Single-phase transformer design with automatic core/copper loss & load-dependent efficiency (`machine_calc.py`).
- [x] Interactive 2D HTML5 prototype with primary/secondary windings and animated magnetic flux lines (`index.html`).
- [ ] Interactive 2D core geometry editing (drag-and-drop windings & core limbs).
- [ ] Level-based engineering challenge mode (Transformers & DC Machines).
- [ ] Community contribution guidelines and documentation.

---

## 🚀 Quick Start (Current Prototype)
You can run the analytical calculator right now using Python 3:

```bash
git clone [https://github.com/asilyigit/emag-sim-2d.git](https://github.com/asilyigit/emag-sim-2d.git)
cd emag-sim-2d
python machine_calc.py