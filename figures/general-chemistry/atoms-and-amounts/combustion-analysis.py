"""Scheme of a combustion analysis with the masses of the worked example (butanedioic acid, 0.2500 g).

The masses of carbon dioxide and water, and from them the elements, are computed from the relative atomic masses.
Used by content/general-chemistry/atoms-and-amounts/empirical-and-molecular-formulas.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

C, H, O = 12.011, 1.008, 15.999
SAMPLE = 0.2500
M = 4 * C + 6 * H + 4 * O
co2 = round(SAMPLE / M * 4 * (C + 2 * O), 4)              # what the balance reads, to 0.1 mg
h2o = round(SAMPLE / M * 3 * (2 * H + O), 4)
mc, mh = co2 / (C + 2 * O) * C, 2 * h2o / (2 * H + O) * H
mo = SAMPLE - mc - mh
n = [mc / C, mh / H, mo / O]

fig = Svg(660, 366, font=13)
Y = 92
fig.arrow(14, Y, 72, Y)
fig.text(40, Y - 12, "O_2 (excess)", 13)
fig.rect(76, Y - 34, 170, 68, fill="#f3ddd2", stroke=RED)
fig.text(161, Y - 44, "furnace", 13, RED, weight="bold")
fig.path([(116, Y + 2), (122, Y + 16), (200, Y + 16), (206, Y + 2)], width=2)
fig.text(161, Y + 10, "sample", 13)
fig.text(161, Y - 13, f"{SAMPLE:.4f} g", 13, weight="bold")
fig.arrow(248, Y, 304, Y)
fig.text(276, Y - 30, "CO_2", 13)
fig.text(276, Y - 11, "+ H_2O", 13)
fig.rect(308, Y - 34, 120, 68, fill="#dde7ee", stroke=BLUE)
fig.text(368, Y - 44, "water absorber", 13, BLUE, weight="bold")
fig.text(368, Y - 4, "gains", 13)
fig.text(368, Y + 15, f"{h2o:.4f} g", 13, weight="bold")
fig.arrow(430, Y, 478, Y)
fig.text(454, Y - 11, "CO_2", 13)
fig.rect(482, Y - 34, 124, 68, fill="#e2ead8", stroke=GREEN)
fig.text(544, Y - 44, "CO_2 absorber", 13, GREEN, weight="bold")
fig.text(544, Y - 4, "gains", 13)
fig.text(544, Y + 15, f"{co2:.4f} g", 13, weight="bold")
fig.arrow(608, Y, 650, Y)
fig.text(630, Y - 11, "O_2", 13)

fig.arrow(368, Y + 36, 368, 188, BLUE)
fig.arrow(544, Y + 36, 544, 188, GREEN)
fig.arrow(161, Y + 36, 161, 188, RED, dash="5 4")
fig.text(376, 162, "2 H per H_2O", 13, BLUE, "start")
fig.text(552, 162, "1 C per CO_2", 13, GREEN, "start")
fig.text(169, 162, "O by difference", 13, RED, "start")
for x, col, el, m, k in ((161, RED, "O", mo, 2), (368, BLUE, "H", mh, 1), (544, GREEN, "C", mc, 0)):
    fig.rect(x - 74, 192, 148, 82, stroke=col, width=2)
    fig.text(x, 214, f"{el}:  {m:.4f} g", 14)
    fig.text(x, 238, f"{1000 * n[k]:.3f} mmol", 14)
    fig.text(x, 262, f"ratio {n[k] / n[2]:.2f}", 14, col, weight="bold")
fig.text(330, 312, "C : H : O = 1 : 1.5 : 1, times 2 gives C_2H_3O_2", 15)
fig.text(330, 344, "M = 118 g/mol is twice 59.04 g/mol, so the molecule is C_4H_6O_4", 15)
fig.save(__file__)
