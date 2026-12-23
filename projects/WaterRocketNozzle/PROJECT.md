# Water Rocket Nozzle CFD Optimization — Project Database

- **Project Folder:** `/Users/weiheng/Documents/Projects/AeroNotts/WaterRocketNozzle`
- **Initialized:** 2026-12-23
- **Skill Chain:** `init-project` → `research` → `cua` → `writing`
- **Reference Guide:** [Water Rocket Nozzle Design & CFD Simulation Accuracy Guide](https://docs.google.com/document/d/1vFRNYCPDOZzyUR5GcBPKsk_bUL3ulFzY0bQU6fFM2lk/edit)

## Locked Project Parameters (Clarity Gate)

| Parameter | Status | Confirmed Value |
| :--- | :--- | :--- |
| Local Project Folder | Locked | `/Users/weiheng/Documents/Projects/AeroNotts/WaterRocketNozzle` |
| Fluid Body Geometry | Locked | Cylindrical tube: $L_b = 900\text{ mm}$ (90 cm), attachment/internal diameter $D_b = 55\text{ mm}$ ($V_{\text{total}} \approx 2.138\text{ L}$) |
| Operating Conditions | Locked | Pressure $P_0 = 10\text{ bar}$ gauge (1.0 MPa gauge; ~11.01 bar abs), **nominal launch water volume $V_w = 1.0\text{ L}$** (~46.8% fill; ~421 mm water column; ~1.14 L air headspace; initially filled to ~1.25 L to offset pre-launch leakage), ambient 101.325 kPa / 25 °C |
| Hard Geometric Constraints | Locked | **Attachment thread (side)** ($0\text{--}42\text{ mm}$ axial, $D_{\text{in}} = 42.57\text{ mm}$ bore, $D_{\text{out}} = 57.1\text{--}59.3\text{ mm}$ thread, $69.3\text{ mm}$ flange), **throat bore ($D_t = 21.91\text{ mm}$)**, and **minimum straight throat length ($L_{\text{throat}} \ge 30.0\text{ mm}$)** from `01_cad/P_Nozzle_Athena_V1.1g_AeroNotts.STL` are **FIXED** (mating interface + pressure-pipe inlet + launcher engagement). |
| Baseline CAD Extracted Dimensions | Locked | Purely converging nozzle, total length $L = 119.50\text{ mm}$: inlet bore $D_{\text{in}} = 42.57\text{ mm}$ ($X_{\text{flow}} = 0\text{--}42.0\text{ mm}$), conical converging section ($19.1^\circ$ half-angle, $L_{\text{conv}} = 46.7\text{ mm}$), straight throat $D_t = 21.91\text{ mm}$ ($L_{\text{throat}} = 29.5\text{ mm}$, $L/D = 1.35$, external latch collar at $101\text{--}105\text{ mm}$), exit lip $1.3\text{ mm}$ rounded flare to $24.16\text{ mm}$. Exact baseline ($C_d=0.95$): $F_0 = 716.3\text{ N}$, $\dot{m}_0 = 15.99\text{ kg/s}$, $Re_0 = 1.10\times 10^6$, $\Delta y_1 = 0.470\ \mu\text{m}$, $t_w \approx 83.4\text{ ms}$, $I_w \approx 34.13\text{ N}\cdot\text{s}$. |
| Nozzle Design Bounds & Manufacturing | Locked | Free to optimize upstream inlet-bore entry fillet, converging contour ($42.57\text{ mm} \to 21.91\text{ mm}$), and optional short diverging exit section downstream of the $\ge 30\text{ mm}$ throat/collar; FDM 3D-printed roughness $k_s \approx 0.05\text{ mm}$. |
| Optimization Objective | Locked | **Maximize net total impulse $I_{\text{tot}} = \int F(t)\,dt$** across the full 10 bar blowdown (Phase I water + Phase III air), subject to no cavitation ($p_{\min} > 3.2\text{ kPa}$). |
| Ansys Environment & Compute | Locked | **Omnissa Horizon Client** (Ansys Workbench / Fluent), **3 CPU cores** allocated to Fluent. |

## Physics Note for 10 bar + Fixed Throat
- **Phase I (Water — ~1.2 L):** Incompressible ($M < 0.05$, ideal Bernoulli $V_e \approx 44.8\text{ m/s}$ at 10 bar gauge). Converging contour from 55 mm to $D_t$ governs $C_d$ and cavitation margin; a long diverging bell risks water-phase flow separation.
- **Phase III (Residual Air — ~0.94 L):** At 10 bar, air blowdown is choked/supersonic ($P/P_{\text{atm}} > 1.89$). Transient VOF testing will directly compare converging-only (truncated at $D_t$) vs. baseline CAD C-D vs. optimized converging contour to maximize **net total impulse**.

## Directory Structure

- `01_cad/` — User baseline nozzle CAD, parametric 2D axisymmetric sketches, and contour coordinate tables
- `02_mesh/` — Ansys Meshing files, mesh quality reports, and Coarse/Medium/Fine GCI grids
- `03_steady_runs/` — Tier 1 steady-state single-phase screening runs (`.cas.h5`, `.dat.h5`, CSV exports)
- `04_transient_vof/` — Tier 2 transient multiphase VOF blowdown validation runs
- `05_evidence/` — Cua Driver step screenshots, residual/monitor plots, and wall $y^+$ plots
- `06_reports/` — Final concise engineering report and QA audit logs
- `07_cua_backup/` — Dedicated Cua Driver local backup folder (`trajectories/`, `screenshots/`, `handoffs/`, and `state.json`)
