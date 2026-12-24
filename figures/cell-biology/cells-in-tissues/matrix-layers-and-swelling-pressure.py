"""Extracellular matrix under an epithelium (left) and computed swelling pressure (right).

Left: schematic, not to scale. Right: ideal Donnan osmotic pressure of a gel with fixed negative charge
c_F in a bath of 1:1 salt c = 0.15 mol/L at 310 K: Pi = R T (sqrt(c_F^2 + 4 c^2) - 2 c).
Used by content/cell-biology/cells-in-tissues/extracellular-matrix.md.
"""
import sys
from math import sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE


def pi_kpa(cf, c=0.15):
    return 8.314 * 310 * (sqrt(cf * cf + 4 * c * c) - 2 * c)      # mol/L * J/mol = kPa


fig = Svg(660, 400, font=13)
fig.text(155, 22, "Matrix below an epithelium (schematic)", weight="bold")
for k in range(4):
    fig.rect(20 + 66 * k, 36, 64, 58, fill="#e9eff3", stroke=INK, rx=5)
    fig.circle(52 + 66 * k, 62, 11, fill="#c9d6de")
    fig.line(52 + 66 * k, 86, 52 + 66 * k, 106, GREEN, 4)
fig.rect(20, 106, 262, 12, fill="#e3d3ae", stroke=OCHRE)
fig.text(20, 137, "basement membrane (tan band)", anchor="start")
for y0 in (160, 176, 256):
    fig.path([(20 + 262 * i / 40, y0 + 5 * sin(i / 3)) for i in range(41)], BLUE, 5)
fig.path([(20 + 262 * i / 40, 200 + 0.5 * i + 6 * sin(i * 1.1)) for i in range(41)], RED, 1.8)
for x in (60, 170):
    fig.line(x, 238, x + 80, 238, INK, 2)
    for i in range(9):
        fig.line(x + 4 + 9 * i, 230, x + 4 + 9 * i, 246, INK, 1.2)
y = 292
for draw, lab in (("g", "integrins, holding the cells"), ("b", "collagen fibres: resist pulling"),
                  ("r", "elastic fibre: recoils"), ("k", "proteoglycans: hold water")):
    if draw == "k":
        fig.line(22, y, 58, y, INK, 2)
        for i in range(5):
            fig.line(24 + 8 * i, y - 6, 24 + 8 * i, y + 6, INK, 1.2)
    elif draw == "r":
        fig.path([(22 + 1.8 * i, y + 5 * sin(i * 0.9)) for i in range(21)], RED, 1.8)
    elif draw == "g":
        fig.line(40, y - 8, 40, y + 8, GREEN, 4)
    else:
        fig.line(22, y, 58, y, BLUE, 5)
    fig.text(70, y + 5, lab, anchor="start")
    y += 27

X0, Y0, SX, SY = 380, 340, 800, 0.75
fig.text(505, 22, "Swelling pressure of a charged gel", weight="bold")
fig.line(X0, Y0, X0 + 262, Y0)
fig.line(X0, Y0, X0, 60)
for c in (0, 0.1, 0.2, 0.3):
    fig.line(X0 + SX * c, Y0, X0 + SX * c, Y0 + 5)
    fig.text(X0 + SX * c, Y0 + 20, f"{c:g}")
for q in (0, 100, 200, 300):
    fig.line(X0 - 5, Y0 - SY * q, X0, Y0 - SY * q)
    fig.text(X0 - 9, Y0 - SY * q + 5, str(q), anchor="end")
fig.text(505, 382, "fixed charge (mol/L)")
fig.text(X0 + 8, 56, "pressure (kPa)", anchor="start")
fig.path([(X0 + SX * 0.3 * i / 70, Y0 - SY * pi_kpa(0.3 * i / 70)) for i in range(71)], INK, 2.6)
for c, lab in ((0.2, "at rest"), (0.25, "squeezed")):
    x, yy = X0 + SX * c, Y0 - SY * pi_kpa(c)
    fig.circle(x, yy, 5, fill=RED if c == 0.2 else BLUE)
    fig.text(x - 12, yy - 6, f"{lab}: {pi_kpa(c):.0f}", anchor="end")
fig.save(__file__)
if "-v" in sys.argv:
    for c in (0.02, 0.2, 0.25):
        r = sqrt(c * c + 0.09)
        print(c, pi_kpa(c), "approx", 2577.34 * c * c / 0.6, "cat", (r + c) / 2, "an", (r - c) / 2)
    print("no salt excess", 2577.34 * .2)
