"""Modelled pH curve of an acid hydrolase, and the oxidase-catalase cycle of a peroxisome.

Used by content/cell-biology/organelles-and-compartments/lysosomes-and-peroxisomes.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

f = lambda pH: 1 / (1 + 10 ** (3.5 - pH) + 10 ** (pH - 6.0))
X = lambda p: 55 + (p - 2) * 41
Y = lambda v: 270 - 200 * v
fig = Svg(660, 330, 13)
fig.text(175, 24, "Lysosome: acid hydrolase (model)", 14, weight="bold")
fig.line(55, 270, 301, 270)
fig.line(55, 270, 55, 60)
for p in range(2, 9):
    fig.line(X(p), 270, X(p), 275)
    fig.text(X(p), 290, str(p))
for v in (0, 0.5, 1):
    fig.line(50, Y(v), 55, Y(v))
    fig.text(46, Y(v) + 4, f"{100 * v:.0f}", anchor="end")
fig.text(178, 313, "pH")
fig.text(60, 52, "active enzyme (%)", anchor="start")
fig.path([(X(2 + 6 * i / 80), Y(f(2 + 6 * i / 80))) for i in range(81)], RED, 2.4)
for p, name, c in ((4.7, "lysosome", RED), (7.2, "cytosol", BLUE)):
    fig.line(X(p), 270, X(p), Y(f(p)), c, 1.2, "4 4")
    fig.circle(X(p), Y(f(p)), 4.5, c, c)
fig.text(X(4.7), 235, "lysosome, 90%", color=RED, box=True)
fig.text(X(6.55), 185, "cytosol, 6%", color=BLUE, anchor="start")
fig.line(X(7.2), 194, X(7.2), 248, BLUE, 1)

fig.text(495, 24, "Peroxisome: peroxide cycle", 14, weight="bold")
fig.rect(345, 42, 300, 270, "#f1ebdd", rx=40)
fig.text(495, 78, "O_2", 16)
fig.text(495, 232, "H_2O_2", 16, RED)
fig.arrow(480, 88, 480, 212)
fig.arrow(510, 212, 510, 88, GREEN, dash="6 4")
fig.text(470, 155, "oxidase", anchor="end", weight="bold")
fig.text(520, 145, "catalase", anchor="start", weight="bold", color=GREEN)
fig.text(520, 163, "half of O_2 back", anchor="start", color=GREEN)
fig.text(385, 112, "RH_2 in")
fig.arrow(410, 108, 474, 112)
fig.arrow(474, 190, 410, 194)
fig.text(385, 198, "R out")
fig.arrow(516, 190, 566, 194, GREEN)
fig.text(588, 199, "H_2O", color=GREEN)
fig.text(495, 285, "net: 2 RH_2 + O_2 → 2 R + 2 H_2O")
fig.save(__file__)
print(f(4.7), f(7.2))
