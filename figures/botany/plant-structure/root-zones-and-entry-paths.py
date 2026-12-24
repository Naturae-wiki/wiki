"""Root tip with its zones (left) and the apoplastic and symplastic routes from soil to xylem (right).

Used by content/botany/plant-structure/roots.md.
"""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE, PAPER

fig = Svg(660, 420, font=13)

# left: longitudinal view, tip at the bottom
C, W, TOP, TIP = 64, 27, 50, 375
fig.text(12, 24, "A  Root tip", anchor="start", weight="bold")


def half(y):
    return W if y < 325 else W * sqrt(max(0, 1 - ((y - 325) / (TIP - 325)) ** 2))


ys = [TOP + (TIP - TOP) * k / 60 for k in range(61)]
fig.path([(C - half(y), y) for y in ys] + [(C + half(y), y) for y in reversed(ys)], fill="#f1ead8", close=True)
low = [y for y in ys if y > 344]
fig.path([(C - half(y), y) for y in low] + [(C + half(y), y) for y in reversed(low)], fill=OCHRE, close=True, width=1.2)
fig.rect(C - 9, TOP, 18, 200, fill="#d9a79d", width=1)
for k in range(8):                                   # hairs: longer (older) further from the tip
    y, l = 62 + 14 * k, 25 - 2.2 * k
    for s in (-1, 1):
        fig.line(C + s * W, y, C + s * (W + l), y, width=1.3)
for y in (172, 200, 230, 262, 288):                  # cell length falls towards the meristem
    fig.line(C - W, y, C + W, y, width=0.8)
for y in range(296, 344, 7):
    fig.line(C - half(y), y, C + half(y), y, width=0.8)
for y0, y1, name, what in ((TOP, 168, "Maturation", "hairs, xylem"), (172, 286, "Elongation", "cells lengthen"),
                           (290, 342, "Division", "meristem"), (347, 375, "Root cap", "")):
    fig.path([(118, y0), (123, y0), (123, y1), (118, y1)], width=1.2)
    m = (y0 + y1) / 2
    fig.text(130, m + (0 if what else 4), name, anchor="start", weight="bold")
    if what:
        fig.text(130, m + 16, what, anchor="start")

# right: one row of cells from the soil to the xylem
fig.text(250, 24, "B  Two routes from the soil to the xylem", anchor="start", weight="bold")
T, B = 110, 250
cells = [(290, 62, "Epidermis"), (358, 62, "Cortex"), (426, 62, "Cortex"), (494, 62, "Endodermis"), (562, 84, "Xylem")]
fig.rect(284, T - 8, 368, B - T + 16, fill="#e6dcc4", width=1)     # wall material: the apoplast
for x, w, name in cells:
    dead = name == "Xylem"
    fig.rect(x, T, w, B - T, fill="#ffffff" if dead else "#cfe0c0", width=1.2, rx=4)
for x, _, name in cells:
    if name != "Cortex":
        fig.text({"Epidermis": 316, "Endodermis": 522, "Xylem": 612}[name], 88, name, weight="bold")
fig.text(423, 88, "Cortex", weight="bold")
fig.rect(521, T - 9, 8, 10, fill=INK)                  # Casparian strip in the radial walls
fig.rect(521, B - 1, 8, 10, fill=INK)
fig.text(262, 184, "Soil")
# symplast
fig.arrow(276, 205, 604, 205, color=BLUE, width=2.4)
# apoplast: along the walls, stopped at the strip, then through the endodermal membrane
fig.path([(268, 254), (516, 254)], color=RED, width=2.4, dash="7 4")
fig.arrow(508, 252, 508, 214, color=RED, width=2.4)
y = 292
fig.line(525, B + 11, 525, y - 14, width=1)
fig.text(525, y, "Casparian strip", weight="bold")
fig.arrow(262, 326, 306, 326, color=BLUE, width=2.4)
fig.text(314, 330, "Symplast: through a membrane, then cell to cell", anchor="start")
fig.path([(262, 356), (304, 356)], color=RED, width=2.4, dash="7 4")
fig.text(314, 360, "Apoplast: in the walls, until the strip blocks it;", anchor="start")
fig.text(314, 379, "then through a membrane into the endodermis", anchor="start")
fig.save(__file__)
