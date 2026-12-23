# Phase 2 — Tier 1 Screening Run Order (Ansys Workbench / Fluent, 3 CPUs)

## Recommended Run Order
Run **C0** first to lock your mesh template and confirm Gates 1–3, then swap the curve for **C1–C7** (you can duplicate the Fluent system in Workbench so Meshing & Fluent settings carry over automatically):
1. `C0_Baseline_AthenaV11g_SpaceClaim.txt` (Control benchmark)
2. `C1_Baseline_EdgeFilletR2_SpaceClaim.txt` (Inlet R2 edge fillet check)
3. `C4_ASME_Ellipse_L35_SpaceClaim.txt` & `C5_Poly5_Bell_L40_SpaceClaim.txt` (Smooth bells — top contenders)
4. `C2_Cone12deg_FilletR2_SpaceClaim.txt` & `C3_Cone30deg_FilletR2_SpaceClaim.txt` (Cone angle bracket)
5. `C6_Poly5_ShortDiv7deg_SpaceClaim.txt` & `C7_Poly5_Div12deg_Eps22_SpaceClaim.txt` (Exit lip / diverging bell test)

## Per-Candidate Steps (5 Minutes Each Once Template Is Built)
1. **SpaceClaim (2D XY Plane):** Insert `C*_SpaceClaim.txt` (**File → Insert → Text File**), close the fluid surface with the $220 \times 440\text{ mm}$ ambient plenum (`02_mesh/tier1_meshing_spec.md`), and assign the 5 Named Selections (`inlet`, `axis`, `nozzle_wall`, `outlet`, `plenum_wall`).
2. **Ansys Meshing:** Apply Face Meshing (Quad Dominant) + Inflation on `nozzle_wall` (**First Layer Thickness = `0.00047 mm`**, **15 layers**, **growth rate 1.20**). Check **Gate 1**: Min Orthogonal Quality $> 0.20$, Max Skewness $< 0.85$.
3. **Fluent (2D Double Precision, 3 CPUs):** Read `03_steady_runs/run_tier1_steady.jou`. It configures `Coupled`, $k\text{-}\omega\text{ SST}$, water at 25 °C, $k_s = 0.05\text{ mm}$, $1.0\text{ MPa}$ gauge inlet, runs 500 iterations to $< 10^{-5}$ residuals, and prints all Gate 2–3 metrics to the console.
4. **Log & Save:** Record the console numbers in `03_steady_runs/tier1_results.csv` (or paste the console output into chat) and save a screenshot of velocity & static pressure contours to `05_evidence/`.
