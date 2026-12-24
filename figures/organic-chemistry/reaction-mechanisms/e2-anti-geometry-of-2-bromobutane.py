"""Top: E2 elimination from 2-bromobutane, with base, hydrogen, two carbons and bromine in one plane (anti-periplanar).
Bottom: Newman projections along C2-C3 of the two conformations with H anti to Br, and the alkene that each gives.
Used by organic-chemistry/reaction-mechanisms/elimination-reactions."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 510)
fig.text(330, 24, "One step: three electron pairs move together", 15, weight="bold")
Y = 118
p = fig.molecule([("", 0, 0), ("", 1.1, 0), ("Br", 1.5, 1.05), ("H", -0.4, -1.05), ("<H_3C", -0.75, 0.55), ("H", -0.95, -0.1),
                  ("H", 1.75, -0.5), ("CH_3", 2.0, 0.15)],
                 [(0, 1, 1), (1, 2, 1), (0, 3, 1), (0, 4, "wedge"), (0, 5, "hash"), (1, 6, "wedge"), (1, 7, "hash")], 190, Y, scale=50,
                 colors={2: RED, 3: BLUE})
fig.text(76, 190, "B^−", 16, BLUE)
for d in (-3.5, 3.5):
    fig.circle(92, 184 + d, 1.8, BLUE, BLUE, 0.5)
hx, hy = p[3]
fig.curved(98, 182, 116, 176, hx - 11, hy + 2, BLUE)
mx, my = (p[0][0] + p[3][0]) / 2, (p[0][1] + p[3][1]) / 2
ccx, ccy = (p[0][0] + p[1][0]) / 2, p[0][1]
fig.curved(mx + 5, my + 2, ccx + 4, my + 14, ccx, ccy + 6, RED)
bx, by = (p[1][0] + p[2][0]) / 2, (p[1][1] + p[2][1]) / 2
fig.curved(bx - 5, by - 2, bx - 34, by - 26, p[2][0] - 9, p[2][1] - 6, RED)
fig.arrow(306, Y, 372, Y)
fig.molecule([("", 0, 0), ("", 1, 0), ("<H_3C", -0.5, 0.87), ("<H", -0.5, -0.87), ("H", 1.5, 0.87), ("CH_3", 1.5, -0.87)],
             [(0, 1, 2), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1)], 452, Y, scale=40)
fig.text(588, Y - 6, "+ B–H", 16)
fig.text(588, Y + 20, "+ Br^−", 16)
fig.text(452, 184, "(E)-but-2-ene", 13)

fig.line(14, 214, 646, 214, "#d0c7ba", 1)
fig.text(330, 240, "Two conformations with H opposite to Br, two alkenes", 15, weight="bold")


def newman(x, y, methyl):
    """Front carbon C2 (Br up, CH3 lower right, H lower left); rear carbon C3 with H down and CH3 at angle methyl."""
    r, R = 27, 52
    ends = {}
    for a, lab, col in ((270, "H", BLUE), (30, "CH_3" if methyl == 30 else "H", INK), (150, "<H_3C" if methyl == 150 else "H", INK)):
        c, s = cos(a * pi / 180), sin(a * pi / 180)
        fig.line(x + r * c, y - r * s, x + R * c, y - R * s, INK, 1.8)
        ends[a] = (c, s, lab, col)
    fig.circle(x, y, r, "none", INK, 1.8)
    for a, lab, col in ((90, "Br", RED), (330, "CH_3", INK), (210, "H", INK)):
        c, s = cos(a * pi / 180), sin(a * pi / 180)
        fig.line(x, y, x + R * c, y - R * s, INK, 1.8)
        ends[a] = (c, s, lab, col)
    for a, (c, s, lab, col) in ends.items():
        fig.molecule([(lab, 0, 0)], [], x + (R + 11) * c, y - (R + 11) * s, size=15, color=col)


for x, methyl, name, note, zig in ((110, 150, "(E)-but-2-ene", "CH_3 groups anti", True), (430, 30, "(Z)-but-2-ene", "CH_3 groups gauche", False)):
    newman(x, 348, methyl)
    fig.arrow(x + 92, 348, x + 134, 348)
    if zig:
        fig.molecule([("", 0, 0), ("", 0.87, 0.5), ("", 1.73, 0), ("", 2.6, 0.5)], [(0, 1, 1), (1, 2, 2), (2, 3, 1)], x + 182, 348, scale=30)
    else:
        fig.molecule([("", 0, 0), ("", 0.5, 0.87), ("", 1.5, 0.87), ("", 2, 0)], [(0, 1, 1), (1, 2, 2), (2, 3, 1)], x + 176, 348, scale=30)
    fig.text(x, 450, note, 13)
    fig.text(x + 176, 392, name, 13)
fig.text(110, 468, "lower energy: main path", 13)
fig.text(430, 468, "crowded: minor path", 13)
fig.text(330, 497, "Front carbon: C2 (centre point). Rear carbon: C3 (circle).", 13, italic=True)
fig.save(__file__)
