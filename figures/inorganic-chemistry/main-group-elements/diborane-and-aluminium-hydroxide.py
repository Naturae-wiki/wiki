"""Left: bridged structure of diborane, B2H6, with bond lengths and the angle at boron. Right: solubility of Al(OH)3
against pH, s = Ksp/[OH-]^3 + K [OH-], with Ksp = 2e-32 and K = 22 (25 °C, Chemistry 2e, modules m68868 and m68814).

Used by inorganic-chemistry/main-group-elements/boron-group.
"""
import sys
from math import acos, cos, degrees, log10, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

BB, BRIDGE, TERM = 177, 133, 119                       # pm
half = acos(BB / 2 / BRIDGE)                            # half the Hb-B-Hb angle
h = BRIDGE * sin(half)
fig = Svg(660, 360)
fig.text(152, 22, "Diborane, B_2H_6", 14, weight="bold")
S = 0.71                                                # pixels per pm
t = TERM * cos(pi / 3)                                  # in-plane projection of the terminal bonds
ty = 40                                                 # drawn vertical offset, for clarity
ATOMS = [("B", -BB / 2, 0), ("B", BB / 2, 0), ("H", 0, h), ("H", 0, -h),
         ("H", -BB / 2 - t * 1.25, ty * 1.6), ("H", -BB / 2 - t * 1.25, -ty * 1.6),
         ("H", BB / 2 + t * 1.25, ty * 1.6), ("H", BB / 2 + t * 1.25, -ty * 1.6)]
BONDS = [(0, 2, 1), (1, 2, 1), (0, 3, 1), (1, 3, 1), (0, 4, "hash"), (0, 5, "wedge"), (1, 6, "hash"), (1, 7, "wedge")]
ATOMS = [(a, ax * S / 34, ay * S / 34) for a, ax, ay in ATOMS]
pos = fig.molecule(ATOMS, BONDS, 152, 165, scale=34, size=17, colors={2: RED, 3: RED})
fig.text(152, pos[2][1] - 16, "bridging H", 13, RED)
fig.text((pos[1][0] + pos[2][0]) / 2 + 30, (pos[1][1] + pos[2][1]) / 2 - 8, "133 pm", 13, RED)
fig.text(pos[7][0] - 4, pos[7][1] + 26, "119 pm", 13)
fig.text(pos[0][0] + 34, pos[0][1] + 5, f"{degrees(2 * half):.0f}°", 13)
fig.text(152, 278, "4 terminal B–H bonds: 8 electrons", 13)
fig.text(152, 298, "2 B–H–B bridges: 2 electrons each", 13, RED)
fig.text(152, 318, "total: 12 valence electrons", 13)
fig.text(152, 338, "(ethane, C_2H_6, has 14)", 13)

fig.line(306, 20, 306, 345, "#c9c0b3", 1)
fig.text(492, 22, "Solubility of Al(OH)_3 at 25 °C", 14, weight="bold")


def x(p):
    return 372 + (p - 3) * 29.5


def y(ls):
    return 50 - ls * 33


for e in range(0, -8, -1):
    fig.line(x(3), y(e), x(12), y(e), "#ddd6ca", 0.8)
    fig.text(x(3) - 6, y(e) + 4.5, "1" if e == 0 else f"10^{{−{-e}}}", 13, anchor="end")
for p in range(3, 13):
    fig.text(x(p), y(-7) + 18, str(p), 13)
acid = [(x(p), y(log10(2e-32 / 10 ** (3 * (p - 14))))) for p in (3.44, 5.767)]
base = [(x(p), y(log10(22 * 10 ** (p - 14)))) for p in (5.66, 12)]
fig.path(acid, RED, 1.5, "7 5")
fig.path(base, BLUE, 1.5, "2 4")
pts = [3.44 + (12 - 3.44) * i / 80 for i in range(81)]
fig.path([(x(p), y(log10(2e-32 / 10 ** (3 * (p - 14)) + 22 * 10 ** (p - 14)))) for p in pts], INK, 2.4)
fig.text(x(4.35), y(-1.6), "Al^{3+}", 14, RED, anchor="start")
fig.text(x(9.6), y(-2.2), "[Al(OH)_4]^−", 14, BLUE, anchor="end")
fig.text(x(6.6), y(-6.6) + 3, "minimum, pH 5.9", 13, anchor="start")
fig.text(492, 322, "pH", 13)
fig.text(492, 342, "vertical axis: s / (mol/L)", 13)
fig.save(__file__)
