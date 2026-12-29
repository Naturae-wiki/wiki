"""Left: the four pairs of gamete classes of a three-point test cross (gene order b-a-c), with the counts
of the worked example. Right: recombination fraction against map distance for r = d, Kosambi and Haldane.

Used by content/genetics/classical-genetics/genetic-maps.md
"""
import sys
from math import exp, tanh
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 370)
TAN = "#e3c48f"
fig.text(155, 24, "Gametes of BAC/bac", 15, weight="bold")
X = {"b": 40, "a": 106, "c": 200}                # drawn roughly to scale: 12 and 18 units
x0, x1 = 24, 216
cases = [("no exchange", [], 1426), ("exchange b–a", [73], 214),
         ("exchange a–c", [153], 334), ("both exchanges", [73, 153], 26)]
for i, (name, cuts, count) in enumerate(cases):
    y = 50 + 78 * i
    fig.text(24, y + 4, name, 13, anchor="start")
    for strand in (0, 1):
        ys = y + 14 + 22 * strand
        edges = [x0] + cuts + [x1]
        for j in range(len(edges) - 1):
            fig.rect(edges[j], ys, edges[j + 1] - edges[j], 17,
                     fill=TAN if (strand + j) % 2 == 0 else "#fff", width=1.2)
        for g, xg in X.items():
            h = (strand + sum(c < xg for c in cuts)) % 2
            fig.text(xg, ys + 13.5, g.upper() if h == 0 else g, 14, weight="bold" if h == 0 else None)
    fig.text(264, y + 39, str(count), 15, weight="bold")
fig.text(264, 54, "offspring", 13)
fig.text(155, 358, "total 2000", 13)

X0, Y0, W, H, DM = 368, 306, 270, 236, 1.5
fig.text(500, 24, "From distance to recombination", 15, weight="bold")
fig.line(X0, Y0, X0 + W, Y0)
fig.line(X0, Y0, X0, Y0 - H)
for d in (0, 50, 100, 150):
    x = X0 + W * d / 150
    fig.line(x, Y0, x, Y0 + 5)
    fig.text(x, Y0 + 19, str(d), 13)
for r in (0, 0.25, 0.5):
    y = Y0 - H * r / 0.55
    fig.line(X0 - 5, y, X0, y)
    fig.text(X0 - 9, y + 5, f"{r:g}", 13, anchor="end")
yh = Y0 - H * 0.5 / 0.55
fig.line(X0, yh, X0 + W, yh, "#8a8278", 1.2, "2 4")
fig.text(X0 + W / 2, 346, "map distance (cM)", 13)
fig.text(X0 + 6, 58, "recombination fraction r", 13, anchor="start")
fig.path([(X0, Y0), (X0 + W * 0.5 / DM, yh)], INK, 1.5, "2 4")
for f, color, dash in ((lambda d: 0.5 * tanh(2 * d), BLUE, None),
                       (lambda d: 0.5 * (1 - exp(-2 * d)), RED, "7 4")):
    fig.path([(X0 + W * i / 70, Y0 - H * f(DM * i / 70) / 0.55) for i in range(71)], color, 2, dash)
fig.line(490, 170, 522, 170, INK, 1.5, "2 4")
fig.text(530, 175, "r = d", 14, INK, "start")
fig.line(490, 196, 522, 196, BLUE, 2)
fig.text(530, 201, "Kosambi", 14, BLUE, "start")
fig.line(490, 222, 522, 222, RED, 2, "7 4")
fig.text(530, 227, "Haldane", 14, RED, "start")
fig.save(__file__)
