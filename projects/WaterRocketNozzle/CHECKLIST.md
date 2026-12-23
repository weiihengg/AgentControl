# Live Project Checklist

> Protocol: **done one → tick one with proof → next**. Keep `[ ] QA sub-agent` unchecked until an independent QA pass succeeds.

## Phase 0 — Project Initialization (`init-project`)
- [x] Initialize local project database folder and core files (`PROJECT.md`, `RULES.md`, `DEFINITION_OF_DONE.md`, `CHECKLIST.md`, and stage subfolders) — *Proof: created in `/Users/weiheng/Documents/Projects/AeroNotts/WaterRocketNozzle` on 2026-12-23*
- [x] Lock Fluid Body Geometry ($L_b = 900\text{ mm}$, $D_b = 55\text{ mm}$, fixed throat $D_t$ from CAD) in `PROJECT.md` — *Proof: recorded in `PROJECT.md` on 2026-12-23*
- [x] Lock Operating Conditions ($P_0 = 10\text{ bar}$ gauge, $V_w = 1.0\text{ L}$ nominal launch fill / 46.8%; 1.25 L initial fill for leakage) in `PROJECT.md` — *Proof: updated in `PROJECT.md` on 2026-12-23*
- [x] Ingest baseline nozzle CAD reference (`01_cad/P_Nozzle_Athena_V1.1g_AeroNotts.SLDPRT`) and lock Nozzle Design Bounds (attachment thread + throat fixed; converging & downstream sections free to optimize) in `PROJECT.md` — *Proof: updated in `PROJECT.md` on 2026-12-23*
- [x] Lock Optimization Objective (maximize net total impulse $I_{\text{tot}}$ across full 10 bar blowdown) in `PROJECT.md` — *Proof: updated in `PROJECT.md` on 2026-12-23*
- [x] Lock Ansys Environment & Compute (Omnissa Horizon Client, 3 CPU cores) in `PROJECT.md` — *Proof: recorded in `PROJECT.md` on 2026-12-23*

## Phase 1 — Analytical Baseline & CUA Workflow Prep (`research` + `cua` prep)
- [x] Compute ideal Bernoulli velocity, Reynolds number, ideal thrust, and first-layer height $\Delta y_1$ for $y^+ \approx 1$ — *Proof: saved to `05_evidence/analytical_baseline.md` on 2026-12-23*
- [x] Extract exact baseline CAD geometry (`D_t = 21.91 mm`, `D_in = 42.57 mm`, `L_t >= 30 mm`, `R = 2 mm` edge fillet) and prep CUA automation assets (`C0..C7_SpaceClaim.txt`, `build_2d_domain_spaceclaim.py`, `tier1_meshing_spec.md`, `run_tier1_steady.jou`, `tier1_results.csv`, `CUA_RUNBOOK.md`) — *Proof: saved in `01_cad/`, `02_mesh/`, `03_steady_runs/`, and `CUA_RUNBOOK.md` on 2026-12-23*

## Phase 2 — Tier 1 Steady-State Screening (`cua` + Ansys Fluent)
- [ ] Build 2D axisymmetric parametric fluid domain + $10D_e \times 20D_e$ ambient plenum in SpaceClaim
- [ ] Generate structured quad-dominant mesh with 12–15 inflation layers (pass Gate 1)
- [ ] Run steady-state $k\text{-}\omega\text{ SST}$ sweep across 6–10 nozzle candidates and rank by $C_d$, $F$, and $p_{\min}$ (pass Gates 2 & 3)

## Phase 3 — Tier 2 Transient VOF & Grid Independence (`cua` + Ansys Fluent)
- [ ] Run 3-grid ASME V&V 20 GCI study on top candidate (pass Gate 4: `GCI < 2%`)
- [ ] Run transient VOF blowdown (`PISO`, `Geo-Reconstruct`, `Co < 0.5`) on top 2–3 candidates (pass Gate 5)

## Phase 4 — Final Concise Report & QA (`writing`)
- [ ] Draft concise final report with winning $(x, r)$ coordinates, comparison table, GCI proof, and contours in `06_reports/`
- [ ] QA sub-agent verification against `DEFINITION_OF_DONE.md`
