"""Electrolysis of sodium chloride solution: membrane cell and potentials of the competing electrode reactions.

Used by physical-chemistry/electrochemistry/electrolysis. Potentials at 25 °C: Chemistry 2e m68870 for
Cl2/Cl- and Na+/Na (standard); water couples calculated at pH 7 and 1 bar. Schematic cell, not to scale.
"""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

dec = 8.314462618 * 298.15 / 96485.33212 * log(10)
fig = Svg(660, 430)

# cell
T, B, LV = 150, 350, 175
fig.rect(30, LV, 145, B - LV, "#eef0dc", "none", 0)
fig.rect(175, LV, 145, B - LV, "#dfe9ef", "none", 0)
fig.path([(30, T), (30, B), (320, B), (320, T)], INK, 2)
fig.line(175, T, 175, B, OCHRE, 3, "7 5")
fig.text(175, B + 20, "membrane for cations", 13, OCHRE)
for x in (62, 268):
    fig.rect(x, 120, 20, 190, "#b9bcc0", INK, 1.5)
fig.path([(72, 120), (72, 62), (140, 62)], INK, 2)
fig.path([(210, 62), (278, 62), (278, 120)], INK, 2)
fig.rect(140, 42, 70, 40, "#ffffff", INK, 2, 4)
fig.text(175, 67, "source", 14)
fig.text(131, 54, "+", 17, weight="bold")
fig.text(219, 54, "−", 17, weight="bold")
fig.arrow(60, 112, 60, 72, RED, 2.2)
fig.text(42, 98, "e^−", 14, RED)
fig.arrow(292, 72, 292, 112, RED, 2.2)
fig.text(310, 98, "e^−", 14, RED)
fig.text(122, 212, "2 Cl^−", 14)
fig.arrow(122, 220, 122, 244)
fig.text(122, 262, "Cl_2 + 2 e^−", 14)
fig.text(222, 200, "2 H_2O + 2 e^−", 14)
fig.arrow(222, 208, 222, 232)
fig.text(222, 250, "H_2 + 2 OH^−", 14)
fig.arrow(145, 300, 205, 300, OCHRE, 2.2)
fig.text(225, 305, "Na^+", 14, OCHRE)
fig.text(140, 305, "Na^+", 14, OCHRE, "end")
fig.text(98, 336, "NaCl solution", 13)
fig.text(248, 336, "NaOH solution", 13)
fig.text(72, 402, "anode: oxidation", 14, weight="bold")
fig.text(278, 402, "cathode: reduction", 14, weight="bold")

# ladder
y = lambda e: 150 - 80 * e
fig.text(395, 20, "E / V", 14, italic=True, anchor="start")
fig.line(420, y(1.5), 420, y(-2.9), INK, 1.5)
for e in (1, 0, -1, -2):
    fig.line(414, y(e), 420, y(e))
    fig.text(409, y(e) + 5, f"{e:+d}".replace("-", "−") if e else "0", 13, anchor="end")
rows = ((1.358, "Cl_2 / Cl^−", RED), (1.229 - 7 * dec, "O_2 / H_2O (pH 7)", RED),
        (-7 * dec, "H_2O / H_2 (pH 7)", BLUE), (-2.71, "Na^+ / Na", BLUE))
for e, name, color in rows:
    fig.line(420, y(e), 470, y(e), color, 2.6, None if color == RED else "7 4")
    fig.text(478, y(e) + 5, f"{name}  {e:+.2f}".replace("-", "−"), 14, color, "start")
fig.text(478, y(1.358) - 14, "at the anode: lowest first", 13, RED, "start")
fig.text(478, y(-0.414) + 27, "at the cathode: highest first", 13, BLUE, "start")
fig.save(__file__)
