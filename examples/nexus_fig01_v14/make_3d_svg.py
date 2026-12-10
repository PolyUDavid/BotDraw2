#!/usr/bin/env python3
"""Panel-b 3D as transparent vector SVG in ORIG pixel coordinates."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyBboxPatch
from matplotlib.path import Path
from matplotlib.patches import PathPatch

# slide pixel coords, y down
X0, Y0, X1, Y1 = 1235, 800, 1725, 1175

T = np.array([1494.0, 838.0])
L = np.array([1351.0, 987.0])
R = np.array([1663.0, 998.0])
B = np.array([1517.0, 1116.0])

LT = np.array([1350.0, 892.0])
AP = np.array([1496.0, 816.0])
RT = np.array([1664.0, 886.0])
O = np.array([1350.0, 1050.0])
F = np.array([1519.0, 1127.0])
RB = np.array([1664.0, 1046.0])
BACK = np.array([1495.0, 969.0])  # hidden floor back corner

def poly(name, deg):
    pts = np.load(f"/tmp/pts_{name}.npy")
    return np.polyfit(pts[:, 0], pts[:, 1], deg)

curves = {k: poly(k, 3 if k == "dec" else 2) for k in ["top", "c2", "c3", "c4", "dec", "b1", "b2", "b3"]}

def curve_pts(coef, x_left, x_right, n=80):
    xs = np.linspace(x_left, x_right, n)
    ys = np.polyval(coef, xs)
    return np.column_stack([xs, ys])

# endpoints on diamond (from earlier intersection)
ends = {
    "c2": ((1404.9, 930.8), (1553.3, 894.2)),
    "c3": ((1378.5, 958.4), (1573.5, 913.3)),
    "c4": ((1355.8, 982.0), (1591.1, 930.0)),
    "dec": ((1394.3, 1020.6), (1604.0, 942.1)),
    "b1": ((1409.0, 1032.1), (1643.5, 1013.7)),
    "b2": ((1423.6, 1043.4), (1614.7, 1037.0)),
    "b3": ((1441.9, 1057.6), (1588.0, 1058.6)),
}

def hexcol(rgb):
    return "#{:02X}{:02X}{:02X}".format(*[int(round(c)) for c in rgb])

# colors sampled along the sheet, top -> bottom
# use contour-following strips
band_colors = [
    (226, 101, 78),    # top tip
    (234, 128, 102),   # above c2
    (242, 158, 128),   # c2-c3
    (248, 188, 162),   # c3-c4
    (252, 214, 196),   # c4-dec
    (214, 230, 240),   # dec-b1
    (176, 208, 228),   # b1-b2
    (146, 188, 214),   # b2-b3
    (112, 162, 201),   # b3-bottom
]

fig_w = (X1 - X0) / 96
fig_h = (Y1 - Y0) / 96
fig = plt.figure(figsize=(fig_w, fig_h), dpi=96)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(X0, X1)
ax.set_ylim(Y1, Y0)  # y down
ax.axis("off")
fig.patch.set_alpha(0)
ax.patch.set_alpha(0)

diamond = np.vstack([T, R, B, L])
clip = Polygon(diamond, closed=True, transform=ax.transData)

def add_poly(pts, color, z=2):
    p = Polygon(pts, closed=True, facecolor=color, edgecolor="none", zorder=z)
    p.set_clip_path(clip)
    ax.add_patch(p)
    return p

def left_boundary_between(p_from, p_to):
    """Walk diamond left side from p_from to p_to (downward), including corner L if crossed."""
    pts = [p_from]
    # if one is on UL and other on LL, include L
    def on_ul(p):
        # distance to segment T-L
        return p[1] <= L[1] + 1.5
    if on_ul(p_from) and (not on_ul(p_to)):
        pts.append(L)
    pts.append(p_to)
    return pts

def right_boundary_between(p_from, p_to):
    pts = [p_from]
    def on_ur(p):
        return p[1] <= R[1] + 1.5
    if on_ur(p_from) and (not on_ur(p_to)):
        pts.append(R)
    pts.append(p_to)
    return pts

# ordered horizontal dividers from top to bottom
# each divider: (left_pt, right_pt, coef or None)
divs = []
divs.append(("top_tip", T, T, None))
for name in ["c2", "c3", "c4", "dec", "b1", "b2", "b3"]:
    lp, rp = ends[name]
    divs.append((name, np.array(lp), np.array(rp), curves[name]))
divs.append(("bot_tip", B, B, None))

def divider_curve(div, n=90):
    name, lp, rp, coef = div
    if coef is None:
        return np.vstack([lp, rp])
    return curve_pts(coef, lp[0], rp[0], n)

for i in range(len(divs) - 1):
    upper = divider_curve(divs[i])
    lower = divider_curve(divs[i + 1])
    # color: interpolate band_colors
    col = band_colors[i]
    # left connector from upper-left to lower-left along diamond
    left_conn = left_boundary_between(upper[0], lower[0])
    right_conn = right_boundary_between(upper[-1], lower[-1])
    poly_pts = []
    poly_pts.extend(upper)  # left to right
    poly_pts.extend(right_conn[1:])  # down right side
    poly_pts.extend(lower[::-1])  # right to left
    poly_pts.extend(left_conn[::-1][1:])  # up left side
    add_poly(np.array(poly_pts), hexcol(col), z=2)

# smooth the band boundaries a bit by overlaying? constant strips may show seams.
# Use many sub-strips by blending adjacent divider curves to reduce banding.
# Rebuild with subdivisions.
# Remove previous polygons and redo finer.
for p in list(ax.patches):
    p.remove()

def blend(div_a, div_b, t, n=100):
    a = divider_curve(div_a, n)
    b = divider_curve(div_b, n)
    # resample both to same count already
    # If one is a point (top/bottom), expand
    if len(a) == 2 and np.allclose(a[0], a[1]):
        a = np.repeat(a[:1], n, axis=0)
    if len(b) == 2 and np.allclose(b[0], b[1]):
        b = np.repeat(b[:1], n, axis=0)
    # match x by interpolating each curve as function of normalized index? 
    # Better interpolate in x across diamond span.
    # Use parameter u in [0,1] along each curve's own x from its left end to right end.
    def resample_u(curve, n=n):
        if np.allclose(curve[0], curve[-1]):
            return np.repeat(curve[:1], n, axis=0)
        u = np.linspace(0, 1, n)
        # arc-length-ish by x monotonic
        xs = curve[:, 0]
        # ensure increasing
        order = np.argsort(xs)
        xs = xs[order]
        ys = curve[order, 1]
        xq = xs[0] + u * (xs[-1] - xs[0])
        yq = np.interp(xq, xs, ys)
        return np.column_stack([xq, yq])
    aa = resample_u(a)
    bb = resample_u(b)
    return (1 - t) * aa + t * bb

NSUB = 6
strip_index = 0
n_bands = len(divs) - 1
for i in range(n_bands):
    c0 = np.array(band_colors[i], dtype=float)
    c1 = np.array(band_colors[min(i + 1, len(band_colors) - 1)], dtype=float)
    for s in range(NSUB):
        t0 = s / NSUB
        t1 = (s + 1) / NSUB
        upper = blend(divs[i], divs[i + 1], t0)
        lower = blend(divs[i], divs[i + 1], t1)
        col = (1 - (t0 + t1) / 2) * c0 + ((t0 + t1) / 2) * c1
        left_conn = left_boundary_between(upper[0], lower[0])
        right_conn = right_boundary_between(upper[-1], lower[-1])
        pts = []
        pts.extend(upper)
        pts.extend(right_conn[1:])
        pts.extend(lower[::-1])
        pts.extend(left_conn[::-1][1:])
        add_poly(np.array(pts), hexcol(col), z=2)

# contour strokes
stroke_colors = {
    "top": (214, 108, 84),
    "c2": (226, 132, 104),
    "c3": (222, 150, 126),
    "c4": (220, 164, 146),
    "dec": (108, 114, 122),
    "b1": (150, 184, 206),
    "b2": (132, 172, 198),
    "b3": (118, 164, 196),
}
stroke_w = {"top": 1.6, "c2": 1.8, "c3": 1.8, "c4": 1.8, "dec": 3.2, "b1": 1.7, "b2": 1.7, "b3": 1.7}

# top small arc: measured span only
top_pts = np.load("/tmp/pts_top.npy")
ax.plot(top_pts[:, 0], top_pts[:, 1], color=hexcol(stroke_colors["top"]), lw=stroke_w["top"], solid_capstyle="round", zorder=4)

for name in ["c2", "c3", "c4", "dec", "b1", "b2", "b3"]:
    lp, rp = ends[name]
    pts = curve_pts(curves[name], lp[0], rp[0], 120)
    ax.plot(pts[:, 0], pts[:, 1], color=hexcol(stroke_colors[name]), lw=stroke_w[name], solid_capstyle="round", zorder=4)

# coordinate box
LIGHT = "#D0D3D8"
GRID = "#D5D8DE"
DARK = "#3C3E40"
LW_LIGHT = 1.15
LW_DARK = 1.7

def line(p, q, color, lw, z=3):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=color, lw=lw, solid_capstyle="butt", zorder=z)

# light box: top edges, right vertical, back vertical
line(LT, AP, LIGHT, LW_LIGHT, z=1)
line(AP, RT, LIGHT, LW_LIGHT, z=1)
line(RT, RB, LIGHT, LW_LIGHT, z=1)
line(AP, np.array([1496.0, 838.0]), LIGHT, LW_LIGHT, z=1)

# floor back edges (light) from origin and right-bottom toward back
line(O, BACK, GRID, 1.0, z=1)
line(RB, BACK, GRID, 1.0, z=1)

# left wall vertical grid b=100 x=1423 from top edge down to horizontal grid
# top edge at x=1423 y=854
line(np.array([1423.0, 854.0]), np.array([1423.0, 962.0]), GRID, 1.0, z=1)
# horizontal grid at mu=30 from left axis to vertical grid, slight rise
line(np.array([1350.0, 968.0]), np.array([1423.0, 961.0]), GRID, 1.0, z=1)

# right wall vertical grids
# top edge right from AP to RT
def top_right_y(x):
    return AP[1] + (x - AP[0]) * (RT[1] - AP[1]) / (RT[0] - AP[0])

for x, yb in [(1552.0, 928.0), (1608.0, 905.0)]:
    line(np.array([x, top_right_y(x)]), np.array([x, yb]), GRID, 1.0, z=1)

# right wall horizontal grid sloping down to right vertical
line(np.array([1568.0, 930.0]), np.array([1664.0, 966.0]), GRID, 1.0, z=1)

# floor internal grids
# rho ticks
tick_rho100 = O + (1401.5 - O[0]) / (F[0] - O[0]) * (F - O)
tick_rho200 = O + (1458.0 - O[0]) / (F[0] - O[0]) * (F - O)
# direction of b
eb = RB - F
# from rho ticks along +b until surface / back
def extend_until_surface_or_back(start, direction, max_len=180):
    # just draw a moderate length visible on floor beside surface
    d = direction / np.linalg.norm(direction)
    return start + d * max_len

# visible floor left: from ticks up-right
line(O, O + eb * 0.42, GRID, 0.9, z=1)
line(tick_rho100, tick_rho100 + eb * 0.28, GRID, 0.9, z=1)
line(tick_rho200, tick_rho200 + eb * 0.18, GRID, 0.9, z=1)

# b tick
tick_b100 = F + (1594.0 - F[0]) / (RB[0] - F[0]) * (RB - F)
erho = F - O
line(tick_b100, tick_b100 - erho * 0.22, GRID, 0.9, z=1)
line(RB, RB - erho * 0.35, GRID, 0.9, z=1)

# dark axes
# left vertical from LT down slightly past O
line(LT, np.array([1350.0, 1056.0]), DARK, LW_DARK, z=5)
# bottom left from slightly left of O to slightly past F
dir_rho = (F - O) / np.linalg.norm(F - O)
line(O - dir_rho * 7, F + dir_rho * 7, DARK, LW_DARK, z=5)
# bottom right from slightly before F to slightly past RB
dir_b = (RB - F) / np.linalg.norm(RB - F)
line(F - dir_b * 6, RB + dir_b * 8, DARK, LW_DARK, z=5)

def perp(direction):
    d = direction / np.linalg.norm(direction)
    return np.array([-d[1], d[0]])

def tick(center, direction, half=6.5, color=DARK, lw=1.5, z=6):
    n = perp(direction)
    line(center - n * half, center + n * half, color, lw, z=z)

# mu ticks: short horizontal to the left of vertical axis
for y in (892.0, 968.0, 1050.0):
    line(np.array([1341.0, y]), np.array([1350.0, y]), DARK, 1.4, z=6)

# rho ticks crossing
tick(tick_rho100, F - O, half=7.0)
tick(tick_rho200, F - O, half=7.0)
# b100 tick
tick(tick_b100, RB - F, half=6.5)

# mu* leader: short gray from near mu* label toward decision right end
# decision right end ~ (1604, 942). mu* label around (1580, 915)
line(np.array([1606.0, 936.0]), np.array([1624.0, 922.0]), "#8A8E94", 1.1, z=6)

out = "/workspace/nexus-redraw/fig01/work_v14/panel_b_3d.svg"
fig.savefig(out, format="svg", transparent=True)
print("wrote", out)
