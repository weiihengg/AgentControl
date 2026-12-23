# CUA Worker Brief — W01: `C0_Baseline_AthenaV11g` (Template Lock)

> **Status:** `READY_ON_USER_GO` (Do NOT execute until user confirms Horizon is signed in and gives the green light.)

## Objective
Run the baseline `Athena V1.1g` nozzle (`C0`) end-to-end in Ansys Workbench (2D Axisymmetric, **3 CPUs**) to lock the reusable Workbench template and verify **Gates 1, 2, 3, and 5 (steady sanity)**.

## Exact Step Sequence (18 Mandatory Milestone Screenshots + Per-Turn Recording)
1. **Isolate Display & Workbench Setup:** Create/verify 1920×1080 `Agent Desktop` virtual display, move Omnissa Horizon Client onto it, start trajectory recording into `07_cua_backup/trajectories/W01_C0_Baseline/`, and capture `01_horizon_desktop_ready.png`. Open/create `Fluid Flow (Fluent)`, set Geometry `Analysis Type = 2D` (`02_workbench_schematic_2d.png`), save as `WaterRocketNozzle_Tier1.wbpj` (`03_workbench_saved.png`).
2. **Geometry (SpaceClaim):** Load `01_cad/build_2d_domain_spaceclaim.py` pointed at `C0_Baseline_AthenaV11g_SpaceClaim.txt` (`04_spaceclaim_script_loaded.png`), run it, and verify the full 2D XY fluid surface (`05_spaceclaim_full_domain.png`), zoomed inlet/converging/throat geometry (`06_spaceclaim_nozzle_zoom.png`), and all 5 Named Selections (`07_spaceclaim_named_selections.png`).
3. **Mesh (Gate 1):** Open Ansys Meshing → apply Quad-Dominant Face Meshing + Inflation on `nozzle_wall` (`0.00047 mm` first layer, 15 layers, 1.20 growth; `08_mesh_inflation_settings.png`). Generate mesh and capture full overview (`09_mesh_full_domain.png`), throat inflation zoom (`10_mesh_throat_inflation_zoom.png`), and Mesh Quality stats (`11_mesh_quality_stats.png`: Min Ortho `> 0.20`, Max Skewness `< 0.85`).
4. **Fluent Steady Solve (Gates 2, 3 & 5):** Launch Fluent 2D Double Precision with **3 Solver Processes** (`12_fluent_launcher_3cpu.png`), run `03_steady_runs/run_tier1_steady.jou`, capture BC/roughness verification (`13_fluent_bc_roughness_check.png`), mid-solve residuals (`14_fluent_mid_solve_residuals.png`), final converged residuals (`15_fluent_converged_residuals.png`), console summary (`16_fluent_console_summary.png`), wall $y^+$ XY plot (`17_fluent_yplus_xy_plot.png`), and velocity/pressure contours (`18_fluent_contours_vel_press.png`).
5. **Handoff:** Write verified numeric outputs and all 18 screenshot paths to `07_cua_backup/handoffs/W01_C0_Baseline_result.md` and exit cleanly for Main Orchestrator audit.
