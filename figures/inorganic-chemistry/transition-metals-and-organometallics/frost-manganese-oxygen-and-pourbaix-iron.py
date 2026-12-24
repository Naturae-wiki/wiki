"""Left: Frost diagram of manganese and oxygen at pH 0. Right: simplified Pourbaix diagram of iron
at 25 °C with dissolved iron at 1e-5 mol/L, computed from standard potentials and solubility products.

Used by content/inorganic-chemistry/transition-metals-and-organometallics/latimer-frost-and-pourbaix-diagrams.md
"""
import sys
from math import log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 370)
GREY = "#cfc8bb"

# Frost: (oxidation number, n E° in V)
MN = [(0, 0), (2, 2 * -1.185), (4, 2 * -1.185 + 2 * 1.23), (7, 2 * -1.185 + 5 * 1.507)]
OX = [(-2, -2 * 1.229), (-1, -0.695), (0, 0)]


def f(N, y):
    return 50 + 26 * (N + 2), 200 - 27 * y


fig.text(170, 20, "Frost diagram, pH 0", 15, weight="bold")
for y in range(-4, 7, 2):
    fig.line(*f(-2, y), *f(7.3, y), GREY, 0.9)
    fig.text(43, f(0, y)[1] + 5, str(y).replace("-", "−"), 13, anchor="end")
for N in range(-2, 8):
    fig.text(f(N, 0)[0], 328, ("+" if N > 0 else "") + str(N).replace("-", "−"), 13)
fig.line(*f(-2, -4.3), *f(-2, 6.2))
fig.line(*f(-2, -4.3), *f(7.3, -4.3))
fig.path([f(*p) for p in MN], BLUE, 2.4)
fig.path([f(*p) for p in OX], RED, 2.4)
fig.line(*f(*OX[0]), *f(*OX[2]), RED, 1.4, "4 4")
fig.line(*f(*MN[1]), *f(*MN[3]), BLUE, 1.4, "4 4")
for p in MN:
    fig.circle(*f(*p), 4, BLUE, BLUE)
for p in OX:
    fig.rect(f(*p)[0] - 4, f(*p)[1] - 4, 8, 8, RED, RED)
fig.text(f(0, 0)[0] + 10, f(0, 0)[1] - 8, "Mn, O_2", 14, anchor="start")
fig.text(f(2, 0)[0], f(2, -2.37)[1] + 20, "Mn^{2+}", 14, BLUE)
fig.text(f(4, 0)[0] + 6, f(4, 0)[1] + 20, "MnO_2", 14, BLUE, "start")
fig.text(f(7, 0)[0] - 10, f(7, 5.165)[1] - 4, "MnO_4^{−}", 14, BLUE, "end")
fig.text(f(-1, 0)[0] + 2, f(0, 0)[1] - 8, "H_2O_2", 14, RED)
fig.text(f(-2, 0)[0] + 7, f(-2, -2.458)[1] + 19, "H_2O", 14, RED, "start")
fig.text(172, 350, "oxidation number N", 13)
fig.raw(f'<text transform="translate(14 185) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        "nE° / V</text>")

# Pourbaix
s = 8.314462618 * 298.15 * log(10) / 96485.33
C, K3, K2 = 1e-5, 4e-38, 1.8e-15
pa = 14 + log10(K3 / C) / 3
pb = 14 + log10(K2 / C) / 2
e_ion = -0.447 + s / 2 * log10(C)


def e32(pH):  # Fe(OH)3 / Fe2+
    return 0.771 + s * (log10(K3 / C) + 3 * (14 - pH))


def e_hyd(pH):  # Fe(OH)3 / Fe(OH)2
    return 0.771 + s * (log10(K3 / K2) + 14 - pH)


def e_met(pH):  # Fe(OH)2 / Fe
    return -0.447 + s / 2 * (log10(K2) + 2 * (14 - pH))


def q(pH, E):
    return 385 + 18.5 * pH, 190 - 115 * E


fig.text(515, 20, "Pourbaix diagram of iron", 15, weight="bold")
fig.rect(q(0, 1.35)[0], q(0, 1.35)[1], 18.5 * 14, 115 * 2.45)
for E in (-1, -0.5, 0, 0.5, 1):
    fig.line(q(0, E)[0] - 5, q(0, E)[1], *q(0, E))
    fig.text(q(0, E)[0] - 8, q(0, E)[1] + 5, str(E).replace("-", "−"), 13, anchor="end")
for p in range(0, 15, 2):
    fig.text(q(p, 0)[0], 333, str(p), 13)
for a, b in (((0, 0.771), (pa, 0.771)), ((pa, 0.771), (pa, 1.35)), ((pa, 0.771), (pb, e32(pb))),
             ((0, e_ion), (pb, e_ion)), ((pb, e_ion), (pb, e32(pb))), ((pb, e32(pb)), (14, e_hyd(14))),
             ((pb, e_ion), (14, e_met(14)))):
    fig.line(*q(*a), *q(*b), INK, 2)
fig.line(*q(0, 1.229), *q(14, 1.229 - 14 * s), BLUE, 1.5, "7 4")
fig.line(*q(0, 0), *q(14, -14 * s), BLUE, 1.5, "7 4")
fig.text(*q(1.5, 0.92), "Fe^{3+}", 14)
fig.text(*q(3, 0.3), "Fe^{2+}", 14)
fig.text(*q(9.6, 0.2), "Fe(OH)_3", 14)
fig.text(*q(12, -0.13), "Fe(OH)_2", 13)
fig.arrow(*q(12, -0.2), *q(12, -0.58), INK, 1.2)
fig.text(*q(5, -0.85), "Fe", 14)
fig.text(*q(9.4, 0.83), "O_2 / H_2O", 13, BLUE)
fig.text(*q(3.2, -0.38), "H^{+} / H_2", 13, BLUE)
fig.text(515, 354, "pH", 13)
fig.raw(f'<text transform="translate(343 185) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        "E / V</text>")
fig.save(__file__)
