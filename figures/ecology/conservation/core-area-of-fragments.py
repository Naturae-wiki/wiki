"""Core area of habitat fragments, used by ecology/conservation/habitat-fragmentation.

Left: 400 ha of forest as one square of 2 km or as 16 squares of 500 m; the core (dark) lies
deeper than 100 m from the edge. Right: core fraction (1 - 2d/L)^2 of a square fragment against
its area, for edge depths d of 50, 100 and 200 m.
"""
import sys
from math import log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 330, 13)
S = 60 / 1000  # px per metre
D = 100


def patch(x, y, side):
    a, m = side * S, D * S
    fig.rect(x, y, a, a, fill="#e3d3ad", width=1.2)
    c = a - 2 * m
    fig.rect(x + m, y + m, c, c, fill="#5B7F3A", stroke="none")


fig.text(70, 22, "One block", weight="bold")
patch(10, 40, 2000)
fig.text(70, 182, "core 324 ha")
fig.text(70, 200, "edge 76 ha")
fig.text(236, 22, "16 fragments", weight="bold")
for i in range(4):
    for j in range(4):
        patch(156 + 43 * i, 40 + 43 * j, 500)
fig.text(236, 232, "core 144 ha")
fig.text(236, 250, "edge 256 ha")
fig.rect(12, 268, 14, 14, fill="#5B7F3A", stroke="none")
fig.text(32, 280, "core", anchor="start")
fig.rect(82, 268, 14, 14, fill="#e3d3ad", width=1)
fig.text(102, 280, "edge zone, 100 m deep", anchor="start")
fig.line(12, 304, 12 + 1000 * S, 304, width=2)
fig.text(82, 308, "1 km", anchor="start")

X0, X1, Y0, Y1 = 380, 622, 268, 40
px = lambda A: X0 + (X1 - X0) * log10(A) / 4
py = lambda f: Y0 - (Y0 - Y1) * f
fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1)
for e in range(5):
    fig.line(px(10 ** e), Y0, px(10 ** e), Y0 + 5)
    fig.text(px(10 ** e), Y0 + 20, f"{10 ** e:,}")
for f in (0, 0.25, 0.5, 0.75, 1):
    fig.line(X0 - 5, py(f), X0, py(f))
    fig.text(X0 - 9, py(f) + 4, f"{f:g}", anchor="end")
fig.text((X0 + X1) / 2, 310, "area of a square fragment (ha)")
fig.text(X0 - 20, 22, "core fraction", anchor="start", weight="bold")
for d, col, dash in ((50, BLUE, None), (100, GREEN, "7 4"), (200, RED, "2 4")):
    pts = [(px(1), py(0))]
    lo = 2 * log10(2 * d / 100)
    for i in range(61):
        A = 10 ** (lo + (4 - lo) * i / 60)
        pts.append((px(A), py((1 - 2 * d / (100 * sqrt(A))) ** 2)))
    fig.path(pts, col, 2.2, dash)
for A in (25, 400):
    fig.circle(px(A), py((1 - 200 / (100 * sqrt(A))) ** 2), 4.5, fill=GREEN)
for k, (d, col, dash) in enumerate(((50, BLUE, None), (100, GREEN, "7 4"), (200, RED, "2 4"))):
    fig.line(X0 + 14, 56 + 20 * k, X0 + 44, 56 + 20 * k, col, 2.2, dash)
    fig.text(X0 + 50, 60 + 20 * k, f"{d} m", anchor="start", color=col)
fig.save(__file__)
