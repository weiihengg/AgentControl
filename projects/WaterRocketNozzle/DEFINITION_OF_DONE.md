# Definition of Done & CFD Quality Standards

A nozzle design is **Done** only when all five quantitative verification gates pass and the final concise report is delivered with reproducible files saved in this folder.

## Five Quantitative CFD Accuracy Gates

| Gate | Metric / Method | Pass Threshold |
| :--- | :--- | :--- |
| **1. Mesh Quality** | Min orthogonal quality, max skewness, inflation growth rate | Orthogonal Quality `> 0.20`, Skewness `< 0.85`, Growth `<= 1.2` |
| **2. Near-Wall Resolution** | Nozzle & throat wall $y^+$ under $k\text{-}\omega\text{ SST}$ | Area-weighted $y^+ \approx 1$ (`max < 5`) |
| **3. Convergence & Conservation** | Scaled residuals, thrust monitor drift, global mass balance | Residuals `< 1e-5`, Drift `< 0.1%`, Mass Imbalance `< 0.1%` |
| **4. Grid Independence (ASME V&V 20)** | 3-grid study (Coarse → Medium → Fine, refinement ratio $r \ge 1.3$) | Fine-grid `GCI < 2%` and Asymptotic Ratio `AR in [0.95, 1.05]` |
| **5. Analytical & Physical Sanity** | Bernoulli $C_d$ check, 1D blowdown ODE trend, cavitation margin | $C_d \in [0.60, 0.99]$, $p_{\min} > 3.2\text{ kPa}$ (or cavitation modeled) |

## Final Deliverables Required

- Winning nozzle geometry specs and $(x, r)$ CAD coordinate table in `01_cad/`
- Candidate comparison matrix ($C_d$, $F_{\max}$, burn time, $I_{\text{tot}}$, $p_{\min}$) in `06_reports/`
- Verification & GCI proof sheet with screenshots and exported CSVs in `05_evidence/`
- Concise final engineering report in `06_reports/` signed off by the QA sub-agent
