"""Left: direction of attack of a nucleophile on a flat carbonyl group and the tetrahedral product.
Right: fraction of a carbonyl compound present as hydrate in water, K/(1 + K), against log10 K, with three compounds.
Used by organic-chemistry/functional-group-chemistry/carbonyl-group-and-nucleophilic-addition."""
import sys
from math import cos, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 440)


def pair(x, y):
    for s in (-3.2, 3.2):
        fig.circle(x + s, y, 1.7, BLUE, BLUE, 0.5)


# left panel, before
fig.text(150, 24, "Attack on a flat carbon", 14, weight="bold")
S = 58
cx, cy = 120, 150
A = [("", 0, 0), ("O", 1.15, 0), ("R", -0.8, -0.45), ("<R'", -0.95, 0.25)]
xs, ys = [a[1] for a in A], [a[2] for a in A]
ox, oy = cx + (min(xs) + max(xs)) / 2 * S, cy - (min(ys) + max(ys)) / 2 * S
p = fig.molecule(A, [(0, 1, 2), (0, 2, "wedge"), (0, 3, "hash")], ox, oy, scale=S)
cx, cy = p[0]
ANGLE = 107
nx, ny = cx + 92 * cos(radians(ANGLE)), cy - 92 * sin(radians(ANGLE))
fig.line(nx + 4, ny + 14, cx - 2, cy - 8, INK, 1.2, "3 4")
pair(nx, ny + 8)
fig.text(nx, ny, "Nu^−", 15)
fig.curved(nx - 8, ny + 12, cx - 52, cy - 45, cx - 6, cy - 7)
fig.curved((cx + p[1][0]) / 2, cy - 7, (cx + p[1][0]) / 2 + 12, cy - 40, p[1][0] + 1, cy - 13)
fig.path([(cx + 26 * cos(radians(a)), cy - 26 * sin(radians(a))) for a in range(8, ANGLE, 9)], INK, 1.2)
fig.text(cx + 24, cy - 30, "about 107°", 13, anchor="start")
fig.text(cx + 100, cy + 26, "π pair goes", 13, RED)
fig.text(cx + 100, cy + 42, "to oxygen", 13, RED)

# after
fig.arrow(120, 208, 120, 250)
fig.text(136, 233, "sp^2 to sp^3", 13, anchor="start")
q = fig.molecule([("", 0, 0), ("O^−", 1.0, -0.35), ("R", -0.6, -0.75), ("<R'", -0.95, -0.1), ("Nu", 0, 1.0)],
                 [(0, 1, 1), (0, 2, "wedge"), (0, 3, "hash"), (0, 4, 1)], 125, 326, scale=S - 4)
fig.text(130, 416, "tetrahedral alkoxide", 13)

# right panel
X0, X1, Y0, Y1 = 330, 640, 360, 70


def px(lk):
    return X0 + (lk + 5) / 12 * (X1 - X0)


def py(f):
    return Y0 - f * (Y0 - Y1)


fig.text(485, 24, "Share of hydrate in water", 14, weight="bold")
fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1)
for lk in range(-4, 7, 2):
    fig.line(px(lk), Y0, px(lk), Y0 + 5)
    fig.text(px(lk), Y0 + 21, str(lk).replace("-", "−"), 13)
for f in (0, 0.5, 1):
    fig.line(X0 - 5, py(f), X0, py(f))
    fig.text(X0 - 9, py(f) + 5, f"{100 * f:.0f}%", 13, anchor="end")
fig.line(X0, py(0.5), px(0), py(0.5), "#b9afa2", 1, "3 4")
fig.line(px(0), py(0.5), px(0), Y0, "#b9afa2", 1, "3 4")
fig.path([(px(-5 + 12 * i / 80), py(10 ** (-5 + 12 * i / 80) / (1 + 10 ** (-5 + 12 * i / 80)))) for i in range(81)], BLUE, 2.2)
for lk, name, dx, dy, anc in ((-3, "propanone", 0, -14, "middle"), (3, "methanal", 0, 26, "middle"),
                              (6, "hexafluoro-", 22, 26, "end")):
    f = 10 ** lk / (1 + 10 ** lk)
    fig.circle(px(lk), py(f), 5, RED, RED)
    fig.text(px(lk) + dx, py(f) + dy, name, 13, anchor=anc)
fig.text(px(6) + 22, py(1) + 42, "propanone", 13, anchor="end")
fig.text(485, 404, "log_{10} K, with K = [hydrate]/[carbonyl]", 13)
fig.save(__file__)
