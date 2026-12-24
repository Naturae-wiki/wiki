"""Addition-elimination at an acyl carbon with curved arrows, and the order of reactivity of the acid derivatives.
Used by organic-chemistry/functional-group-chemistry/nucleophilic-acyl-substitution."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 370)
S = 42


def dots(x, y):
    for s in (-3.2, 3.2):
        fig.circle(x + s, y, 1.7, BLUE, BLUE, 0.5)


def acyl(x, y, z, s=S):
    return fig.molecule([("", 0, 0), ("O", 0, 1.05), ("<R", -0.87, -0.5), (z, 0.87, -0.5)],
                        [(0, 1, 2), (0, 2, 1), (0, 3, 1)], x, y, scale=s)


y = 110
fig.text(170, 24, "1. Addition", 14, weight="bold")
fig.text(480, 24, "2. Elimination", 14, weight="bold")
fig.text(24, y + 60, "Nu^−", 15, BLUE)
dots(20, y + 42)
p = acyl(118, y, "Z")
fig.curved(26, y + 34, 58, y - 8, p[0][0] - 6, p[0][1] - 3)
mx, my = p[0][0], (p[0][1] + p[1][1]) / 2
fig.curved(mx + 6, my, mx + 36, my - 8, p[1][0] + 10, p[1][1] - 2)
fig.equilibrium(192, y, 244)
t = fig.molecule([("", 0, 0), ("O^−", 0, 1.05), ("<R", -1, 0), ("Z", 1, 0), ("Nu", 0, -1.05)],
                 [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)], 330, y, scale=S)
dots(t[1][0], t[1][1] - 13)
fig.curved(t[1][0] - 7, t[1][1] - 16, t[1][0] - 40, t[1][1] + 6, t[0][0] - 5, (t[0][1] + t[1][1]) / 2)
fig.curved((t[0][0] + t[3][0]) / 2, y + 4, t[3][0] - 8, y + 38, t[3][0] + 1, y + 12)
fig.text(330, y + 80, "tetrahedral intermediate", 13, italic=True)
fig.arrow(414, y, 466, y)
fig.molecule([("", 0, 0), ("O", 0, 1.05), ("<R", -0.87, -0.5), ("", 0.8, -0.46)], [(0, 1, 2), (0, 2, 1), (0, 3, 1)], 535, y, scale=S)
fig.text(574, y + 43, "Nu", 15, anchor="start")
fig.text(600, y + 6, "+", 17)
fig.text(630, y + 6, "Z^−", 15)
fig.line(14, 208, 646, 208, "#d0c7ba", 1)
fig.text(14, 230, "Order of reactivity towards nucleophiles", 14, anchor="start", weight="bold")
for x, z, name in ((80, "Cl", "acyl chloride"), (230, "OCOR", "anhydride"), (400, "OR'", "ester"), (560, "NH_2", "amide")):
    acyl(x, 278, z, 36)
    fig.text(x, 324, name, 13)
for x in (155, 320, 480):
    fig.text(x, 288, ">", 20, RED, weight="bold")
fig.arrow(60, 340, 600, 340, BLUE)
fig.text(330, 360, "better electron donor, poorer leaving group", 13, BLUE)
fig.save(__file__)
