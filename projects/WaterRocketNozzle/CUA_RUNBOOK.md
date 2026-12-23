# Cua Driver Execution Runbook — AgentControl `cua` Standard

> **Status:** `PREPPED_NOT_STARTED` (Do NOT launch Cua Driver until the user confirms Omnissa Horizon Client is signed in and gives the go-ahead.)

---

## 1. Main Orchestrator + Fresh Worker Sub-Agent Architecture
To prevent context drift across long Ansys GUI runs, execution is strictly split into two roles:

- **Main Orchestrator (Persistent):**
  - Owns `PROJECT.md`, `CHECKLIST.md`, `03_steady_runs/tier1_results.csv`, and `07_cua_backup/state.json`.
  - Spawns **one fresh worker sub-agent per bounded candidate/stage** (`W01` for `C0`, `W02` for `C1`, etc.) using `07_cua_backup/handoffs/WORKER_TEMPLATE.md`.
  - Audits every worker's saved screenshots and numeric console outputs against `DEFINITION_OF_DONE.md` **before** ticking `CHECKLIST.md` (**done one → tick one with proof → next**).
  - Never marks `[ ] QA sub-agent` complete until an independent QA pass verifies all five gates.
- **Fresh Worker Sub-Agent (Ephemeral, One Bounded Mission):**
  - Reads `07_cua_backup/state.json` + its single assigned brief (`07_cua_backup/handoffs/W##_<id>_brief.md`).
  - Operates exclusively on the isolated **Cua Driver virtual display** (`Agent Desktop`, 1920×1080, 1:1 non-Retina) with session label `water-rocket-cfd` and trajectory recording into `07_cua_backup/trajectories/W##_<id>/`.
  - Saves generous screenshots + console logs + returns a structured result file (`07_cua_backup/handoffs/W##_<id>_result.md`), then exits cleanly.

---

## 2. Omnissa Horizon Pixel-Stream Strategy (Script-First)
Because Omnissa Horizon streams a remote Windows desktop, macOS Accessibility cannot inspect Windows controls inside Ansys Workbench, SpaceClaim, Meshing, or Fluent:
1. **Minimize GUI Clicking via Automation Scripts:**
   - **Geometry (SpaceClaim):** Execute `01_cad/build_2d_domain_spaceclaim.py` inside SpaceClaim's Script Editor to build the exact 2D XY fluid surface, $220 \times 440\text{ mm}$ ambient plenum, and all 5 Named Selections (`inlet`, `axis`, `nozzle_wall`, `outlet`, `plenum_wall`).
   - **Solver (Fluent, 3 CPUs):** Launch Fluent 2D Double Precision (`-t3`) and run `03_steady_runs/run_tier1_steady.jou` (`File -> Read -> Journal...`) so solver setup, FDM roughness ($k_s = 0.05\text{ mm}$), BCs, 500 iterations, and Gate 2–3 reports run deterministically.
2. **Generous Screenshot Policy (18 Mandatory Milestone PNGs + Continuous Per-Turn Capture):**
   Every worker enables `start_recording` into `07_cua_backup/trajectories/W##_<id>/` (capturing `before.png`, `after.png`, and `click.png` on every action) **and** saves 18 dedicated milestone PNGs into `07_cua_backup/screenshots/<C#>/` (mirroring key gate proofs into `05_evidence/`):
   - **Stage 0 — Environment & Workbench (3 PNGs):**
     - `01_horizon_desktop_ready.png` — Omnissa Horizon on 1920×1080 `Agent Desktop` + mapped shared folder visible
     - `02_workbench_schematic_2d.png` — Workbench schematic showing Geometry Properties `Analysis Type = 2D`
     - `03_workbench_saved.png` — Saved project (`WaterRocketNozzle_Tier1.wbpj`) with clean status icons
   - **Stage 1 — SpaceClaim Geometry & Named Selections (4 PNGs):**
     - `04_spaceclaim_script_loaded.png` — Script Editor showing `build_2d_domain_spaceclaim.py` with active `CURVE_FILE`
     - `05_spaceclaim_full_domain.png` — Full 2D XY fluid surface (55 mm tube + nozzle + $220 \times 440\text{ mm}$ plenum)
     - `06_spaceclaim_nozzle_zoom.png` — Zoomed view of $R = 2\text{ mm}$ inlet corner, converging contour, and $\ge 30\text{ mm}$ throat
     - `07_spaceclaim_named_selections.png` — Named Selections panel confirming all 5 boundaries (`inlet`, `axis`, `nozzle_wall`, `outlet`, `plenum_wall`)
   - **Stage 2 — Ansys Meshing & Gate 1 Proof (4 PNGs):**
     - `08_mesh_inflation_settings.png` — Details panel confirming `nozzle_wall` inflation (`0.00047 mm` first layer, 15 layers, 1.20 growth)
     - `09_mesh_full_domain.png` — Full-domain quad-dominant mesh overview
     - `10_mesh_throat_inflation_zoom.png` — Zoomed throat/wall view confirming smooth 15-layer inflation with zero pinched cells
     - `11_mesh_quality_stats.png` — Mesh Quality statistics panel (Min Ortho Quality, Max Skewness, Element Count — **Gate 1 proof**)
   - **Stage 3 — Fluent Setup & Live Solve (4 PNGs):**
     - `12_fluent_launcher_3cpu.png` — Fluent Launcher confirming **2D**, **Double Precision**, and **3 Solver Processes**
     - `13_fluent_bc_roughness_check.png` — Verification of `water-liquid` (997 kg/m³), $k\text{-}\omega\text{ SST}$, $1.0\text{ MPa}$ inlet, and $k_s = 0.05\text{ mm}$ wall roughness
     - `14_fluent_mid_solve_residuals.png` — Mid-run residual & monitor snapshot (iter ~150–250) to catch oscillations early
     - `15_fluent_converged_residuals.png` — Final converged residuals (`< 1e-5`) + flat thrust/mass-flow monitor history (**Gate 3 proof**)
   - **Stage 4 — Post-Processing & Gates 2 / 3 / 5 Proof (3 PNGs):**
     - `16_fluent_console_summary.png` — Full console printout (`mdot-in`, `mdot-out`, mass imbalance, axial force, $p_{\min}$, `yplus-avg`, `yplus-max`)
     - `17_fluent_yplus_xy_plot.png` — Wall $y^+$ vs. axial coordinate $X$ plot along `nozzle_wall` (**Gate 2 proof**)
     - `18_fluent_contours_vel_press.png` — Velocity magnitude & static pressure contours (separation + cavitation margin check)
   - **Error / Stall Diagnostics:** Any unexpected popup, warning, divergence, or stall immediately saves `99_error_<step>.png` before escalating.

---

## 3. Stall Watchdogs & Alternate-Approach Retry Ladder
| Trigger Condition | Watchdog Action |
| :--- | :--- |
| **UI Unchanged (2 consecutive snapshots after an action)** | Do **not** repeat the same click. Escalate down the **Alternate-Approach Ladder**: (1) Script/TUI command → (2) Windows keyboard shortcut (`Alt+F`, `Ctrl+S`, `Tab`, `Enter`) → (3) Zoomed-crop pixel click → (4) Save diagnostic screenshot, abort worker cleanly, and report to Main Orchestrator. |
| **Solver Actively Iterating** | Poll every **20–30 s** without clicking inside the Fluent viewport. |
| **Solver Hung (iteration counter unchanged for 3 consecutive polls / 90 s) or Diverged** | Capture screenshot immediately, stop calculation cleanly, record failure in `W##_result.md`, and escalate to Main Orchestrator (never fabricate convergence). |
| **Horizon SSO / MFA / Reconnect Prompt** | **Pause immediately** and hand control to the user. Never attempt credential entry. |

---

## 4. Evidence-Based Step Gates (Must Pass Before Advancing)
1. **Geometry Gate:** Closed 2D XY surface + all 5 Named Selections verified in `02_spaceclaim_domain.png`.
2. **Gate 1 (Mesh Quality):** Min Orthogonal Quality `> 0.20`, Max Skewness `< 0.85`, inflation growth `<= 1.2` verified in `03_mesh_stats.png` & `04_mesh_throat_zoom.png`.
3. **Gate 2 (Near-Wall $y^+$):** Area-weighted $y^+ \approx 1$ (`max < 5`) verified in `06_fluent_console.png`.
4. **Gate 3 (Convergence & Mass Balance):** Scaled residuals `< 1e-5`, thrust drift `< 0.1%`, mass imbalance `< 0.1%` verified in `05_fluent_residuals.png` & `06_fluent_console.png`.
5. **Gate 5 Sanity Check (Steady):** $C_d \in [0.60, 0.99]$ and $p_{\min} > 3.2\text{ kPa}$ logged into `03_steady_runs/tier1_results.csv`.

---

## 5. Pre-Flight Checklist (Confirm Before Launching CUA)
- [ ] Omnissa Horizon Client is open, signed into the remote Windows desktop, and Ansys Workbench is visible.
- [ ] Windows mapped path to `/Users/weiheng/Documents/Projects/AeroNotts/WaterRocketNozzle` is confirmed and updated in `07_cua_backup/state.json` and `01_cad/build_2d_domain_spaceclaim.py`.
- [ ] Cua Driver Accessibility & Screen Recording permissions are verified on macOS.
