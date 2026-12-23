# CUA Worker Sub-Agent Handoff Template

## Mission Metadata
- **Worker ID:** `W##`
- **Candidate / Scope:** `<Candidate_ID>`
- **Session Label:** `water-rocket-cfd`
- **Trajectory Dir:** `07_cua_backup/trajectories/W##_<Candidate_ID>/`
- **Screenshot Dir:** `07_cua_backup/screenshots/<Candidate_ID>/`

## Inputs
- Curve file (Windows mapped path): `<WIN_PATH>\01_cad\candidates\<Candidate_ID>_SpaceClaim.txt`
- SpaceClaim script: `<WIN_PATH>\01_cad\build_2d_domain_spaceclaim.py`
- Meshing spec: `02_mesh/tier1_meshing_spec.md`
- Fluent journal: `<WIN_PATH>\03_steady_runs\run_tier1_steady.jou` (2D Double Precision, **3 CPUs**)

## Mandatory Evidence Outputs
1. Enable trajectory recording (`before.png`, `after.png`, `click.png` per action) into `Trajectory Dir`.
2. Save all **18 milestone screenshots** (`01_horizon_desktop_ready.png` through `18_fluent_contours_vel_press.png`, as defined in `CUA_RUNBOOK.md`) in `Screenshot Dir`, plus `99_error_<step>.png` on any popup/stall/divergence.
3. Write structured summary to `07_cua_backup/handoffs/W##_<Candidate_ID>_result.md` containing:
   - Status: `PASS` / `FAIL` / `BLOCKED`
   - Numeric values read directly from Meshing & Fluent console (`Min_Ortho_Quality`, `Max_Skewness`, `mdot_in`, `mdot_out`, `Mass_Imbalance_pct`, `Cd`, `Axial_Thrust_N`, `p_min_Pa`, `yplus_avg`, `yplus_max`)
   - Paths to all saved screenshots and `.cas.h5`/`.dat.h5` files
   - Any stall/retry events encountered

## Stop Conditions
- Stop immediately and return `BLOCKED` if Omnissa Horizon asks for login/MFA or disconnects.
- Stop and return `FAIL` (with diagnostic screenshot) if any step fails after exhausting the 3-tier Alternate-Approach Ladder or if Fluent diverges.
