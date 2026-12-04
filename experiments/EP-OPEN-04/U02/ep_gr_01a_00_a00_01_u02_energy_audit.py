#!/usr/bin/env python3
"""
EP-GR-01A-00 / A00-01
Audit-only energy ledger for the frozen U02 three-unit positive-control model.

This script does NOT modify the U02 Hamiltonian and does NOT claim that
the three-unit scattering state is a stable EP object or a true S-1 medium.
Dependencies: numpy, scipy, pandas
Run: python ep_gr_01a_00_a00_01_u02_energy_audit.py
"""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp

N, MASS, K, W, D = 3, 1.0, 20.0, 2.0, 1.0
ALPHA, V0, DT_MAX, T_END = 0.5, 1.0, 0.005, 8.0
RTOL, ATOL = 1e-11, 1e-13

def rhs(_t, y):
    x, p, z, s = np.asarray(y).reshape(4, N)
    force = np.zeros(N)
    sdot = -W**2 * z.copy()
    for i in range(N):
        for j in range(i + 1, N):
            dx = x[j] - x[i]
            delta = max(0.0, D - abs(dx))
            th = np.tanh(z[i] + z[j])
            cij = 1.0 + ALPHA * th
            fij = K * delta * cij * np.sign(dx)
            force[i] -= fij
            force[j] += fij
            q = 0.5 * K * delta**2 * ALPHA * (1.0 - th**2)
            sdot[i] -= q
            sdot[j] -= q
    return np.concatenate((p / MASS, force, s, sdot))

def energy_components(y):
    x, p, z, s = np.asarray(y).reshape(4, N)
    e_trans = float(np.sum(p**2) / (2.0 * MASS))
    e_internal_kin = float(np.sum(s**2) / 2.0)
    e_internal_pot = float(np.sum(W**2 * z**2) / 2.0)
    e_contact = 0.0
    for i in range(N):
        for j in range(i + 1, N):
            delta = max(0.0, D - abs(x[j] - x[i]))
            e_contact += 0.5 * K * delta**2 * (
                1.0 + ALPHA * np.tanh(z[i] + z[j])
            )
    total = e_trans + e_internal_kin + e_internal_pot + e_contact
    return {
        "E_translation": e_trans,
        "E_internal_kinetic": e_internal_kin,
        "E_internal_oscillator_potential": e_internal_pot,
        "E_contact": float(e_contact),
        "E_total": float(total),
    }

def main():
    # Frozen archived U02 initial condition: x=(0,1.2,2.4), p=(1,0,0), z=s=0.
    y0 = np.array([
        [0.0, 1.2, 2.4],
        [V0, 0.0, 0.0],
        [0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0],
    ]).ravel()

    # Same three units, same finite-space reference convention, mutually
    # separated, at rest, with no internal excitation.
    y_bg = np.array([
        [0.0, 3.0, 6.0],
        [0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0],
    ]).ravel()
    e_bg = energy_components(y_bg)["E_total"]

    sol = solve_ivp(
        rhs, (0.0, T_END), y0, method="DOP853",
        rtol=RTOL, atol=ATOL, max_step=DT_MAX, dense_output=True
    )
    if not sol.success:
        raise RuntimeError(sol.message)

    times = np.linspace(0.0, T_END, 16001)
    Y = sol.sol(times).reshape(4, N, -1)
    rows = []
    internal_series = []
    momentum_series = []
    for k, t in enumerate(times):
        yk = Y[:, :, k].ravel()
        parts = energy_components(yk)
        parts["time"] = float(t)
        parts["P_total"] = float(np.sum(Y[1, :, k]))
        parts["E_excess_vs_U02_reference"] = parts["E_total"] - e_bg
        rows.append(parts)
        internal_series.append(
            parts["E_internal_kinetic"] +
            parts["E_internal_oscillator_potential"]
        )
        momentum_series.append(parts["P_total"])

    df = pd.DataFrame(rows)
    df.to_csv(Path(__file__).with_name("a00_01_u02_energy_ledger.csv"), index=False)

    ipeak = int(np.argmax(internal_series))
    initial = df.iloc[0].to_dict()
    peak = df.iloc[ipeak].to_dict()
    final = df.iloc[-1].to_dict()
    max_energy_drift = float(np.max(np.abs(df["E_total"] - df["E_total"].iloc[0])))
    max_momentum_drift = float(np.max(np.abs(df["P_total"] - df["P_total"].iloc[0])))

    summary = {
        "project": "EP-GR-01A-00 / A00-01",
        "model": "Frozen U02 three-unit classical positive-control Hamiltonian",
        "parameters": {
            "N": N, "m": MASS, "K": K, "omega": W, "D": D,
            "alpha": ALPHA, "initial_speed": V0, "max_step": DT_MAX,
            "T_end": T_END, "rtol": RTOL, "atol": ATOL
        },
        "reference_state": {
            "description": "same three units, separated, at rest, z=s=0",
            "H_reference": e_bg,
            "interpretation_limit": "U02 finite reference only; not a true S-1 background"
        },
        "initial_state_ledger": initial,
        "maximum_internal_energy_state": peak,
        "final_state_ledger": final,
        "numerical_audits": {
            "max_abs_energy_drift": max_energy_drift,
            "max_abs_total_momentum_drift": max_momentum_drift
        },
        "physical_verdict": {
            "stable_localized_object_identified": False,
            "self_binding": "NOT PRESENT in the frozen U02 positive contact model",
            "rest_energy_of_stable_object": None,
            "energy_excess_computed": True,
            "meaning": "scattering/interaction energy ledger only; not particle rest energy",
            "M_E": "NOT COMPUTABLE: no admitted stable rest state and no independently fixed c_* mapping",
            "M_i": "NOT COMPUTABLE as a localized dressed object; bare full-system COM mass is not an emergent object mass",
            "M_p_M_a": "NOT COMPUTABLE: no external gravity coupling or autonomous long-range source in U02"
        },
        "claim_boundary": [
            "This is an audit-only calculation; the frozen U02 Hamiltonian is unchanged.",
            "The third unit is a minimal transfer environment, not a physical S-1 continuum.",
            "U02 is one-dimensional and is a classical positive control, not a native EP closure.",
            "A00-01 cannot report a stable-object rest energy until a stable object/background pair exists."
        ]
    }
    Path(__file__).with_name("a00_01_u02_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()