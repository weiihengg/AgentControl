# =============================================================================
# Ansys SpaceClaim Script — Automated 2D Axisymmetric Fluid Domain Builder
# Project: AeroNotts Water Rocket Nozzle Optimization (Athena V1.1g, Dt=21.91mm)
# Usage: Inside SpaceClaim -> File -> New -> Script -> Open this file,
#        set CURVE_FILE to the Windows path of any C*_SpaceClaim.txt, and Run.
# =============================================================================

import os

# >>> UPDATE THIS PATH TO YOUR HORIZON MAPPED FOLDER <<<
CURVE_FILE = r"Z:\Projects\AeroNotts\WaterRocketNozzle\01_cad\candidates\C0_Baseline_AthenaV11g_SpaceClaim.txt"

PLENUM_RADIUS_MM = 220.0   # 10 * D_e (~220 mm)
PLENUM_LENGTH_MM = 440.0   # 20 * D_e (~440 mm)

# 1. Read (X, R) curve points in mm -> convert to meters for SpaceClaim API
pts_mm = []
with open(CURVE_FILE, "r") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("polyline") or line.startswith("#"):
            continue
        parts = line.split()
        pts_mm.append((float(parts[0]), float(parts[1])))

x_inlet, r_inlet = pts_mm[0]
x_exit,  r_exit  = pts_mm[-1]
x_plenum_end     = x_exit + PLENUM_LENGTH_MM

def P(x_mm, y_mm):
    return Point2D.Create(MM(x_mm), MM(y_mm))

# 2. Sketch in XY Plane (Z = 0)
ViewHelper.SetSketchPlane(Plane.PlaneXY)

# Draw nozzle inner wall polyline (inlet -> exit)
nozzle_curves = []
for i in range(len(pts_mm) - 1):
    p0 = P(pts_mm[i][0], pts_mm[i][1])
    p1 = P(pts_mm[i+1][0], pts_mm[i+1][1])
    if p0 != p1:
        res = SketchLine.Create(p0, p1)
        nozzle_curves.append(res.CreatedCurves[0])

# Draw boundary loop closing the 2D axisymmetric fluid domain:
#   inlet:       (x_inlet, 0) -> (x_inlet, r_inlet)
#   plenum_wall: (x_exit, r_exit) -> (x_exit, PLENUM_RADIUS_MM)
#   outlet_top:  (x_exit, PLENUM_RADIUS_MM) -> (x_plenum_end, PLENUM_RADIUS_MM)
#   outlet_end:  (x_plenum_end, PLENUM_RADIUS_MM) -> (x_plenum_end, 0)
#   axis:        (x_plenum_end, 0) -> (x_inlet, 0)
e_inlet  = SketchLine.Create(P(x_inlet, 0.0), P(x_inlet, r_inlet)).CreatedCurves[0]
e_pwall  = SketchLine.Create(P(x_exit, r_exit), P(x_exit, PLENUM_RADIUS_MM)).CreatedCurves[0]
e_out1   = SketchLine.Create(P(x_exit, PLENUM_RADIUS_MM), P(x_plenum_end, PLENUM_RADIUS_MM)).CreatedCurves[0]
e_out2   = SketchLine.Create(P(x_plenum_end, PLENUM_RADIUS_MM), P(x_plenum_end, 0.0)).CreatedCurves[0]
e_axis   = SketchLine.Create(P(x_plenum_end, 0.0), P(x_inlet, 0.0)).CreatedCurves[0]

# 3. Exit Sketch Mode -> SpaceClaim auto-generates the 2D fluid surface
ViewHelper.SetViewMode(InteractionMode.Solid)

# 4. Create Exact Named Selections matching run_tier1_steady.jou
body = GetRootPart().Bodies[0]
edges = list(body.Edges)

inlet_edges, axis_edges, pwall_edges, outlet_edges, nwall_edges = [], [], [], [], []
for e in edges:
    mid = e.EvalMid().Point
    xm = mid.X * 1000.0
    ym = mid.Y * 1000.0
    if abs(xm - x_inlet) < 0.05 and ym < r_inlet:
        inlet_edges.append(e)
    elif abs(ym) < 0.05:
        axis_edges.append(e)
    elif abs(xm - x_exit) < 0.05 and ym > r_exit + 0.1:
        pwall_edges.append(e)
    elif abs(ym - PLENUM_RADIUS_MM) < 0.05 or abs(xm - x_plenum_end) < 0.05:
        outlet_edges.append(e)
    else:
        nwall_edges.append(e)

def make_ns(name, edge_list):
    if edge_list:
        NamedSelection.Create(Selection.Create(edge_list), Selection.Empty(), name)

make_ns("inlet", inlet_edges)
make_ns("axis", axis_edges)
make_ns("plenum_wall", pwall_edges)
make_ns("outlet", outlet_edges)
make_ns("nozzle_wall", nwall_edges)

print("Built 2D fluid domain from:", os.path.basename(CURVE_FILE))
print("Named Selections -> inlet:", len(inlet_edges), "axis:", len(axis_edges),
      "nozzle_wall:", len(nwall_edges), "plenum_wall:", len(pwall_edges), "outlet:", len(outlet_edges))
