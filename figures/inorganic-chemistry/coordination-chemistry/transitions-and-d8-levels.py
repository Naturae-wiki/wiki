"""Left: the three kinds of electronic transition of a complex on a schematic orbital diagram.
Right: triplet states of an octahedral ion with eight d electrons against the splitting, for a repulsion parameter
B = 893 cm^-1 (formulas in the page), with the three bands of the worked example.
Used by content/inorganic-chemistry/coordination-chemistry/colour-of-complexes.md"""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 400, font=13)
for y, n, name, c, dash in ((62, 3, "ligand π*, empty", INK, "6 4"), (150, 2, "e_g, metal", RED, None),
                            (222, 3, "t_{2g}, metal", GREEN, None), (338, 3, "ligand, full", BLUE, None)):
    x0 = 105 - (n * 40 - 8) / 2
    for i in range(n):
        fig.line(x0 + 40 * i, y, x0 + 40 * i + 32, y, c, 2.8, dash)
    fig.text(176, y + 5, name, 13, c, "start")
fig.arrow(64, 334, 64, 228, INK, 2)
fig.text(72, 285, "LMCT", 14, anchor="start", weight="bold")
fig.arrow(98, 218, 98, 156, INK, 2)
fig.text(106, 192, "d–d", 14, anchor="start", weight="bold")
fig.arrow(146, 218, 146, 68, INK, 2)
fig.text(153, 108, "MLCT", 14, anchor="start", weight="bold")
fig.text(140, 24, "one electron moves", 14, weight="bold")
fig.text(140, 380, "energies not to scale", 13)
fig.line(294, 14, 294, 388, INK, 1)

B = 893.0
X = lambda d: 360 + 205 * d / 12000
Y = lambda e: 340 - 290 * e / 30000
fig.text(480, 24, "eight d electrons, octahedral", 14, weight="bold")
fig.line(X(0), Y(0), X(0), Y(31000))
fig.line(X(0), Y(0), X(12000) + 6, Y(0), RED, 2.6)
for e in (0, 10, 20, 30):
    fig.line(X(0) - 5, Y(e * 1000), X(0), Y(e * 1000))
    fig.text(X(0) - 8, Y(e * 1000) + 5, str(e), 13, anchor="end")
for d in (0, 4, 8, 12):
    fig.line(X(d * 1000), Y(0), X(d * 1000), Y(0) + 5)
    fig.text(X(d * 1000), Y(0) + 20, str(d), 13)
fig.text(462, 380, "splitting Δ_o / 1000 cm^{−1}", 13)
fig.text(368, 50, "energy / 1000 cm^{−1}", 13, anchor="start")


def upper(d, s):
    return 0.5 * (15 * B + 3 * d + s * sqrt(225 * B * B + d * d - 18 * B * d))


D = [200 * k for k in range(61)]
fig.path([(X(d), Y(d)) for d in (0, 12000)], INK, 2.2)
fig.path([(X(d), Y(upper(d, -1))) for d in D], BLUE, 2.2, "8 4")
fig.path([(X(d), Y(upper(d, 1))) for d in D], GREEN, 2.2, "3 4")
for e, s in ((0, "^3A_{2g}"), (12000, "^3T_{2g}"), (upper(12000, -1), "^3T_{1g}"), (upper(12000, 1), "^3T_{1g}")):
    fig.text(X(12000) + 12, Y(e) + 5, s, 14, anchor="start")
for x, e in ((-9, 8600), (0, upper(8600, -1)), (9, upper(8600, 1))):
    fig.arrow(X(8600) + x, Y(0) - 2, X(8600) + x, Y(e), OCHRE, 1.8)
fig.save(__file__)
