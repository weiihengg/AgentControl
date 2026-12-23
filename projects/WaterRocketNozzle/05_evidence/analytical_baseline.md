# Phase 1 — Analytical Baseline (`research`)

- **Date:** 2026-12-23
- **Tube Geometry:** $L_b = 900\text{ mm}$, $D_b = 55\text{ mm}$ ($A_b = 23.7583\text{ cm}^2$, $V_{\text{total}} = 2.1382\text{ L}$)
- **Launch Water Fill:** $V_w = 1.00\text{ L}$ (46.8% fill, $H_w = 420.9\text{ mm}$; initially filled to 1.25 L for pre-launch leakage)
- **Air Headspace:** $V_{\text{air}} = 1.1382\text{ L}$ ($H_{\text{air}} = 479.1\text{ mm}$)
- **Operating Pressure:** $P_0 = 10.0\text{ bar}$ gauge ($11.013\text{ bar}$ abs), $T = 25\ ^\circ\text{C}$, $\rho_w = 997\text{ kg/m}^3$, $\mu_w = 8.90 \times 10^{-4}\text{ Pa}\cdot\text{s}$

## Key Hydrodynamic Benchmarks

| Metric | Value | Notes |
| :--- | :--- | :--- |
| Ideal Bernoulli velocity at $t = 0$ | `44.79 m/s` | $V_{\text{ideal}} = \sqrt{2 \Delta P / \rho_w}$ |
| Water Mach number ($c_w = 1{,}497\text{ m/s}$) | `0.0299` | Strictly incompressible ($M < 0.05$) |
| Adiabatic air pressure at water exhaustion ($\gamma = 1.4$) | `4.56 bar abs` (`3.54 bar gauge`) | Phase III air blowdown remains choked ($P/P_{\text{atm}} = 4.50 > 1.89$) |
| Ideal Bernoulli velocity at end of water phase | `26.66 m/s` | Average ideal speed $\approx 35.73\text{ m/s}$ |
| Nominal FDM wall roughness ($k_s$) | `0.05 mm` | 3D-printed surface finish |

## First-Layer Mesh Height ($\Delta y_1$ for $y^+ \approx 1$) & Preliminary Sizing ($C_d = 0.95$)

| Fixed $D_t$ (mm) | $A_t$ ($\text{mm}^2$) | Peak $F_0$ (N) | $\dot{m}_0$ (kg/s) | $\text{Re}_{\text{throat}}$ | $\Delta y_1$ for $y^+ = 1$ ($\mu\text{m}$) | Est. Water Burn $t_w$ (ms) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8.0 | 50.27 | 95.5 | 2.13 | 401,386 | 0.43 | 586.2 |
| 10.0 | 78.54 | 149.2 | 3.33 | 501,733 | 0.43 | 375.2 |
| 12.0 | 113.10 | 214.9 | 4.80 | 602,079 | 0.44 | 260.5 |
| 14.0 | 153.94 | 292.5 | 6.53 | 702,426 | 0.45 | 191.4 |
| 16.0 | 201.06 | 382.0 | 8.53 | 802,773 | 0.46 | 146.6 |
| 18.0 | 254.47 | 483.5 | 10.79 | 903,119 | 0.46 | 115.8 |
| 20.0 | 314.16 | 596.9 | 13.33 | 1,003,466 | 0.47 | 93.8 |
| 21.5 | 363.05 | 689.8 | 15.40 | 1,078,726 | 0.47 | 81.2 |

*Next step once exact $D_t$ is extracted from `01_cad/P_Nozzle_Athena_V1.1g_AeroNotts.SLDPRT` (or STEP export): interpolate the exact $\Delta y_1$, lock the $10 D_e \times 20 D_e$ ambient plenum dimensions, and build the candidate nozzle sweep.*
