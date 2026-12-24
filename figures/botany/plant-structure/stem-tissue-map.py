"""Cross-section of a young eudicot stem with its three tissue systems, and five cell types drawn in section.

Used by content/botany/plant-structure/plant-tissues.md.
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE, PAPER

fig = Svg(660, 480, font=13)
CX, CY, R = 165, 158, 128


def ellipse(x, y, rx, ry, angle, fill):
    fig.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" '
            f'transform="rotate({angle:.0f} {x:.1f} {y:.1f})"/>')


fig.circle(CX, CY, R, fill="#cfe0c0", width=4)
fig.circle(CX, CY, R - 7, fill="#f1ead8", width=1)
N = 8
for k in range(N):
    a = 2 * pi * k / N + pi / 8
    for d, rx, ry, c in ((96, 6, 13, OCHRE), (82, 9, 16, "#a9c4d6"), (61, 13, 15, "#d9a79d")):
        ellipse(CX + d * cos(a), CY + d * sin(a), rx, ry, a * 180 / pi, c)
a = -pi / 8                                         # the bundle that carries the labels
LX = 330
rows = [  # radius and angle of the point, label height, text, bold part
    (R - 3, -1.02, 36, "Epidermis", "dermal tissue"),
    (108, -0.72, 70, "Cortex", "ground tissue (parenchyma)"),
    (96, a, 104, "Fibre cap", "sclerenchyma"),
    (82, a, 138, "Phloem", "vascular tissue, outer side"),
    (0, 0, 171, "Pith", "ground tissue (parenchyma)"),
    (61, a + 2 * pi / N, 206, "Xylem", "vascular tissue, inner side"),
]
for r, t, y, name, what in rows:
    x0, y0 = CX + r * cos(t), CY + r * sin(t)
    fig.circle(x0, y0, 2.5, fill=INK)
    fig.line(x0, y0, LX - 6, y - 4, width=1)
    fig.text(LX, y, name, anchor="start", weight="bold")
    fig.text(LX + 78, y, what, anchor="start")

fig.text(330, 318, "Cells in cross-section (not to scale)", weight="bold")
Y = 372


def cell(x, r, wall, lumen, wallfill):
    fig.circle(x, Y, r, fill=wallfill, width=1.2)
    fig.circle(x, Y, r - wall, fill=lumen, width=1)


LIVE = "#cfe0c0"
cell(66, 30, 3, LIVE, PAPER)
hexa = [(198 + 31 * cos(pi * k / 3), Y + 31 * sin(pi * k / 3)) for k in range(6)]
fig.path(hexa, fill="#d8c08a", width=1.2, close=True)
fig.circle(198, Y, 21, fill=LIVE, width=1)           # corners stay thick, sides thin
cell(330, 30, 20, "#ffffff", OCHRE)
cell(462, 36, 6, "#ffffff", "#d9a79d")
cell(588, 30, 3, LIVE, PAPER)
fig.circle(626, Y + 12, 11, fill="#8fae78", width=1.2)
for x, name, l1, l2 in (
        (66, "Parenchyma", "thin wall", "living"),
        (198, "Collenchyma", "thick corners", "living"),
        (330, "Fibre", "thick, lignified", "usually dead"),
        (462, "Vessel element", "lignified, hollow", "dead"),
        (594, "Sieve element", "+ companion cell", "living")):
    fig.text(x, 428, name, weight="bold")
    fig.text(x, 447, l1)
    fig.text(x, 466, l2)
fig.save(__file__)
