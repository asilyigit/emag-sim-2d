"""
EMagSim 2D - Core Analytical Engine (Prototype v0.2)
Calculates magnetic circuit parameters and single-phase transformer design
including automatic core loss, copper loss, and load-dependent efficiency.
"""

import math

MU_0 = 4 * math.pi * 1e-7  # Permeability of free space (H/m)
SILICON_STEEL_DENSITY = 7650.0  # kg/m^3
COPPER_RESISTIVITY_20C = 1.68e-8  # Ohm*m


def calculate_magnetic_circuit(
    turns: int,
    current_amp: float,
    core_length_m: float,
    core_area_m2: float,
    relative_permeability: float,
    air_gap_m: float = 0.0,
):
    """Calculate MMF, Reluctance, Magnetic Flux, and Flux Density."""
    if core_area_m2 <= 0 or core_length_m <= 0:
        raise ValueError("Core length and cross-sectional area must be positive.")

    mmf = turns * current_amp
    reluctance_core = core_length_m / (MU_0 * relative_permeability * core_area_m2)
    reluctance_gap = air_gap_m / (MU_0 * core_area_m2) if air_gap_m > 0 else 0.0
    total_reluctance = reluctance_core + reluctance_gap

    flux_wb = mmf / total_reluctance
    flux_density_t = flux_wb / core_area_m2
    saturated = flux_density_t > 1.6

    return {
        "MMF (A-t)": round(mmf, 3),
        "Reluctance Core (A-t/Wb)": round(reluctance_core, 2),
        "Reluctance Air Gap (A-t/Wb)": round(reluctance_gap, 2),
        "Total Reluctance (A-t/Wb)": round(total_reluctance, 2),
        "Magnetic Flux (mWb)": round(flux_wb * 1000, 4),
        "Flux Density (T)": round(flux_density_t, 4),
        "Core Saturated Warning": saturated,
    }


def calculate_single_phase_transformer(
    power_va: float,
    v_primary: float,
    v_secondary: float,
    frequency_hz: float = 50.0,
    max_flux_density_t: float = 1.2,
    mean_magnetic_path_m: float = 0.45,
    specific_core_loss_w_per_kg: float = 1.3,
    current_density_a_per_mm2: float = 3.0,
    load_ratio: float = 1.0,
    power_factor: float = 1.0,
    stacking_factor: float = 0.9,
):
    """
    Calculate single-phase transformer design parameters with automatic
    core (iron) loss, winding copper loss, and load-dependent efficiency.
    """
    if power_va <= 0 or v_primary <= 0 or v_secondary <= 0 or frequency_hz <= 0:
        raise ValueError("Power, voltages, and frequency must be positive.")

    # Empirical net iron core cross-sectional area (A_i ~ k * sqrt(S))
    k_factor = 1.15
    core_area_cm2 = k_factor * math.sqrt(power_va)
    core_area_m2 = core_area_cm2 * 1e-4

    # EMF per turn: E_t = 4.44 * f * B_max * A_i
    emf_per_turn = 4.44 * frequency_hz * max_flux_density_t * core_area_m2
    turns_primary = max(1, round(v_primary / emf_per_turn))
    turns_secondary = max(1, round(v_secondary / emf_per_turn))
    turns_ratio = turns_primary / turns_secondary

    # Rated currents
    i_primary = power_va / v_primary
    i_secondary = power_va / v_secondary

    # Core (iron) loss from mass and specific core loss (scales ~ (B/1.5)^2 * (f/50)^1.3)
    gross_core_area_m2 = core_area_m2 / stacking_factor
    core_volume_m3 = gross_core_area_m2 * mean_magnetic_path_m
    core_mass_kg = core_volume_m3 * SILICON_STEEL_DENSITY
    core_loss_w = (
        core_mass_kg
        * specific_core_loss_w_per_kg
        * ((max_flux_density_t / 1.5) ** 2)
        * ((frequency_hz / 50.0) ** 1.3)
    )

    # Wire cross-sectional areas and mean length per turn (MLT)
    wire_area_p_m2 = (i_primary / current_density_a_per_mm2) * 1e-6
    wire_area_s_m2 = (i_secondary / current_density_a_per_mm2) * 1e-6
    core_side_m = math.sqrt(gross_core_area_m2)
    mean_length_turn_m = 4.0 * core_side_m * 1.35  # ~35% allowance for bobbin & coil build

    # Winding resistances and rated copper losses (I^2 * R)
    r_primary = COPPER_RESISTIVITY_20C * (turns_primary * mean_length_turn_m) / wire_area_p_m2
    r_secondary = COPPER_RESISTIVITY_20C * (turns_secondary * mean_length_turn_m) / wire_area_s_m2
    p_cu_rated_w = (i_primary ** 2) * r_primary + (i_secondary ** 2) * r_secondary

    # Output power and efficiency at given load ratio x and power factor
    p_out_w = load_ratio * power_va * power_factor
    total_loss_w = core_loss_w + (load_ratio ** 2) * p_cu_rated_w
    efficiency_pct = (p_out_w / (p_out_w + total_loss_w)) * 100.0 if p_out_w > 0 else 0.0

    # Max efficiency load ratio: x_opt = sqrt(P0 / Pk)
    x_max_eff = math.sqrt(core_loss_w / p_cu_rated_w) if p_cu_rated_w > 0 else 0.0

    return {
        "Rated Power (VA)": round(power_va, 2),
        "Core Area Net (cm2)": round(core_area_cm2, 2),
        "Core Mass Est. (kg)": round(core_mass_kg, 2),
        "EMF per Turn (V/turn)": round(emf_per_turn, 4),
        "Primary Turns (N1)": turns_primary,
        "Secondary Turns (N2)": turns_secondary,
        "Turns Ratio (N1/N2)": round(turns_ratio, 3),
        "Primary Resistance (Ohm)": round(r_primary, 3),
        "Secondary Resistance (Ohm)": round(r_secondary, 4),
        "Core Loss P0 (W)": round(core_loss_w, 2),
        "Rated Copper Loss Pk (W)": round(p_cu_rated_w, 2),
        "Load Ratio (x)": load_ratio,
        "Efficiency (%)": round(efficiency_pct, 2),
        "Max Efficiency Load Ratio": round(x_max_eff, 3),
    }


if __name__ == "__main__":
    print("--- EMagSim 2D: Magnetic Circuit Prototype ---")
    sample_result = calculate_magnetic_circuit(
        turns=200,
        current_amp=1.5,
        core_length_m=0.40,
        core_area_m2=0.0004,
        relative_permeability=2500,
        air_gap_m=0.0005,
    )
    for key, value in sample_result.items():
        print(f"{key}: {value}")

    print("\n--- EMagSim 2D: Single-Phase Transformer Loss & Efficiency ---")
    tx_result = calculate_single_phase_transformer(
        power_va=500,
        v_primary=220,
        v_secondary=12,
        frequency_hz=50,
        max_flux_density_t=1.2,
        load_ratio=1.0,
        power_factor=0.9,
    )
    for key, value in tx_result.items():
        print(f"{key}: {value}")