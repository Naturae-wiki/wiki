"""The citric acid cycle as a ring: eight intermediates with their carbon counts, and what enters and leaves.

The carbon counts are checked against the CO2 released at each step. Used by content/biochemistry/metabolism/citric-acid-cycle.md
"""
import sys
from math import atan2, cos, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

# (intermediate, carbons, number of CO2 lost in the step that leaves it, label of what that step gives, colour)
NODES = [("oxaloacetate", 4, -2, None, INK), ("citrate", 6, 0, None, INK), ("isocitrate", 6, 1, "NADH + CO_2", RED),
         ("2-oxoglutarate", 5, 1, "NADH + CO_2", RED), ("succinyl-CoA", 4, 0, "GTP or ATP", BLUE),
         ("succinate", 4, 0, "QH_2", GREEN), ("fumarate", 4, 0, "+ H_2O", INK), ("malate", 4, 0, "NADH", GREEN)]
for i, n in enumerate(NODES):
    assert n[1] - n[2] == NODES[(i + 1) % 8][1]
fig = Svg(660, 480, font=13)
CX, CY, RX, RY = 330, 252, 190, 160
pos = lambda a: (CX + RX * sin(radians(a)), CY - RY * cos(radians(a)))
for i, (name, c, co2, gives, col) in enumerate(NODES):
    a = 45 * i - 22.5
    pts = [pos(a + 14 + k * 1.5) for k in range(12)]
    if i in (0, 4):                                       # short gaps at the top and the bottom: straight arrows
        d = 17 if i == 0 else -17
        fig.arrow(CX - d, pos(a)[1], CX + d, pos(a)[1], col, 2.4)
    else:
        fig.path(pts[:-1], col, 2.4)
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        fig.arrow(x1, y1, x2 + 3 * cos(atan2(y2 - y1, x2 - x1)), y2 + 3 * sin(atan2(y2 - y1, x2 - x1)), col, 2.4)
    x, y = pos(a)
    fig.rect(x - 54, y - 18, 108, 36, fill="#fbf8f2", stroke=INK, width=1.2, rx=6)
    fig.text(x, y - 2, name, 13, weight="bold")
    fig.text(x, y + 13, f"{c} C", 13)
    if gives:
        m = a + 22.5
        px, py = pos(m)
        ux, uy = sin(radians(m)), -cos(radians(m))
        anchor = "start" if ux > .3 else "end" if ux < -.3 else "middle"
        fig.text(px + 14 * ux, py + 22 * uy + 5, gives, 13, col, anchor=anchor, weight="bold")
    fig.text(CX + (RX - 28) * sin(radians(a + 22.5)), CY - (RY - (38 if i in (0, 4) else 24)) * cos(radians(a + 22.5)) + 5, str(i + 1), 13)
fig.text(CX, 28, "acetyl-CoA (2 C) + H_2O enter, CoA leaves", 13, INK, weight="bold")
fig.arrow(CX, 38, CX, 90)
fig.text(CX, 226, "Per acetyl group", 14, weight="bold")
fig.text(CX, 248, "2 CO_2", 13, RED)
fig.text(CX, 268, "3 NADH, 1 QH_2", 13, GREEN)
fig.text(CX, 288, "1 GTP or ATP", 13, BLUE)
fig.save(__file__)
