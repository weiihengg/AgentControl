# Phase 2 — Tier 1 Steady-State Meshing & Domain Specification

## 1. 2D Axisymmetric Fluid Domain (SpaceClaim)
- **Plane:** XY plane ($X$ = axial flow direction, $Y \ge 0$ = radial coordinate $R$, $Y = 0$ = symmetry `axis`).
- **Upstream Tube Section:** $X \in [-200\text{ mm}, 0\text{ mm}]$, $R = 27.50\text{ mm}$ ($D_b = 55\text{ mm}$). *(Tier 2 transient VOF extends this to $X = -900\text{ mm}$ for exact $1.0\text{ L}$ water + $1.138\text{ L}$ air volume.)*
- **Nozzle Profile:** Import any `01_cad/candidates/C*_SpaceClaim.txt` file via **Design → File → Insert → Text File (3D Curve)**, then close the surface loop with:
  1. Vertical inlet edge at $X = -200\text{ mm}$ from $Y = 0$ to $Y = 27.50\text{ mm}$ (`inlet`)
  2. Downstream **Ambient Plenum**: $10D_e$ radial ($Y = 220\text{ mm}$) $\times$ $20D_e$ axial ($X_{\text{exit}} + 440\text{ mm}$) so atmospheric jet expansion has zero artificial wall confinement.
  3. Horizontal symmetry axis at $Y = 0$ (`axis`) from $X = -200\text{ mm}$ to $X_{\text{exit}} + 440\text{ mm}$.

## 2. Mandatory Named Selections (Exact Names for `run_tier1_steady.jou`)
| Named Selection | Boundary Type in Fluent | Geometry |
| :--- | :--- | :--- |
| `inlet` | `pressure-inlet` ($1.0\text{ MPa}$ gauge) | Vertical upstream edge at $X = -200\text{ mm}$ |
| `axis` | `axis` | Horizontal centerline at $Y = 0$ |
| `nozzle_wall` | `wall` ($k_s = 0.05\text{ mm}$, $C_s = 0.5$) | Inner tube wall + nozzle converging/throat/exit wall |
| `outlet` | `pressure-outlet` ($0\text{ Pa}$ gauge) | Top and right outer edges of the $220 \times 440\text{ mm}$ ambient plenum |
| `plenum_wall` | `wall` (smooth, no-slip) | Vertical exterior nozzle exit-lip wall connecting exit rim to plenum top |

## 3. Structured Quad-Dominant Mesh Settings (Gate 1 & Gate 2 Targets)
- **Method:** `All Triangles` OFF $\to$ **Face Meshing** (Quadrilateral Dominant / Mapped where split into 3–4 rectangular blocks: upstream tube, nozzle contraction/throat, jet core, outer plenum).
- **Global Element Size:** `1.0 mm` inside nozzle & jet core; `4.0–8.0 mm` biased toward outer plenum boundaries.
- **Inflation on `nozzle_wall`:**
  - Option: **First Layer Thickness**
  - First Layer Height: **$\Delta y_1 = 0.00047\text{ mm}$** ($0.47\ \mu\text{m}$, targets $y^+ \approx 1.0$ at $Re_0 = 1.10 \times 10^6$)
  - Maximum Layers: **15**
  - Growth Rate: **1.20**
- **Gate 1 Pass Criteria:** Min Orthogonal Quality $> 0.20$, Max Skewness $< 0.85$.
