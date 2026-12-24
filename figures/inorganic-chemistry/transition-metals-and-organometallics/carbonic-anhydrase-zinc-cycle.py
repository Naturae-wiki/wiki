"""Catalytic cycle at the zinc ion of carbonic anhydrase, in the direction of CO2 hydration.
Three histidine nitrogens hold the zinc; the fourth ligand changes. Net charges count the
neutral histidines, the zinc ion and the fourth ligand only.

Used by content/inorganic-chemistry/transition-metals-and-organometallics/metals-in-biology.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

fig = Svg(660, 400)


def site(x, y, charge):
    """Zinc at (x, y) with three N of histidine below and one bond upward to O at (x, y - 46)."""
    for dx, dy in ((-34, 26), (0, 40), (34, 26)):
        r = (dx * dx + dy * dy) ** 0.5
        fig.line(x + 13 * dx / r, y + 13 * dy / r, x + dx * (1 - 10 / r), y + dy * (1 - 10 / r))
        fig.text(x + dx, y + dy + 5, "N", 15, BLUE)
    fig.text(x, y + 5, "Zn", 16, weight="bold")
    fig.line(x, y - 11, x, y - 37)
    fig.text(x, y + 66, "net charge " + charge, 13)


fig.text(330, 22, "Zinc in carbonic anhydrase (N = nitrogen of a histidine)", 15, weight="bold")
# A: hydroxide
site(120, 125, "1+")
fig.text(114, 84, "OH^{−}", 16, RED, "start")
fig.text(120, 58, "1  zinc hydroxide", 14)
# B: bicarbonate, O-C(=O)-OH
site(500, 125, "1+")
fig.text(500, 84, "O", 16, RED)
fig.line(509, 74, 527, 64)
fig.text(535, 65, "C", 16)
fig.line(542, 65, 561, 76)
fig.line(545, 60, 564, 71)
fig.text(571, 86, "O", 16, RED)
fig.line(541, 53, 556, 45)
fig.text(558, 45, "OH", 16, RED, "start")
fig.text(490, 58, "2  bicarbonate", 14, anchor="end")
# C: water
site(310, 315, "2+")
fig.text(304, 274, "OH_2", 16, RED, "start")
fig.text(296, 250, "3  zinc-bound water", 14)
# arrows
fig.arrow(185, 125, 435, 125, INK, 2)
fig.text(310, 112, "+ CO_2", 15, GREEN)
fig.text(310, 146, "O attacks the carbon", 13)
fig.arrow(470, 205, 385, 295, INK, 2)
fig.text(445, 262, "+ H_2O", 15, GREEN, "start")
fig.text(430, 284, "− HCO_3^{−} leaves", 15, GREEN, "start")
fig.arrow(245, 295, 150, 205, INK, 2)
fig.text(180, 262, "− H^{+}", 15, GREEN, "end")
fig.text(180, 284, "to a histidine, then", 13, anchor="end")
fig.text(180, 301, "to the solution", 13, anchor="end")
fig.save(__file__)
