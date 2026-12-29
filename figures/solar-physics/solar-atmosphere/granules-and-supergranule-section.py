"""Vertical section through one supergranule, 30 Mm wide, drawn to scale (16 px per Mm both ways).

Used by solar-physics/solar-atmosphere/granulation-and-supergranulation. Thirty granules of 1 Mm tile
the surface; cool downdrafts merge with depth into fewer, wider spaced ones. The cell width at depth z
follows d = 4 H_rho = (8/3) z, the estimate of the page. The pattern of downdrafts is schematic.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, PALE

S, X0, Y0 = 16, 100, 130
d = Diagram(650, 375)
X = lambda x: X0 + S * x
Y = lambda z: Y0 + S * z
d.line([(X(0) - 24, Y(6)), (X(30) + 24, Y(6))], color=PALE["ochre"], lw=12 * S)  # a wide line, so that it lies below
# granules: one arch per Mm
for i in range(30):
    d.line([(X(i), Y0), (X(i + .2), Y0 - 4), (X(i + .8), Y0 - 4), (X(i + 1), Y0)], color=RED, lw=1.5)


def down(kids, z0, z1, x):
    for k in kids:
        d.line([(X(k), Y(z0)), (X(k + (x - k) * .35), Y(z0 + (z1 - z0) * .6)), (X(x), Y(z1))], color=BLUE, lw=1.3)


# levels: spacing 1, 3.3, 10 and 30 Mm, at depths of roughly 3/8 of the spacing
lev = [([i for i in range(31)], .2), ([10 * i / 3 for i in range(10)], 1.6), ([10 * i for i in range(4)], 4.5),
       ([0, 30], 11)]
for (a, za), (b, zb) in zip(lev, lev[1:]):
    for x in b:
        down([k for k in a if min(b, key=lambda q: (abs(q - k), abs(q - 15) * -1)) == x], za, zb, x)
for x in (0, 30):
    d.line([(X(x), Y(10.5)), (X(x), Y(12) - 2)], color=BLUE, lw=3, arrow=True)
# broad upflow and surface outflow
for x in (11.5, 15, 18.5):
    d.line([(X(x), Y(11.4)), (X(x), Y(8.2))], color=RED, lw=3, arrow=True)
for s in (-1, 1):
    d.line([(X(15 + s * 2), Y0 - 20), (X(15 + s * 12.5), Y0 - 20)], color=INK, lw=2.5, arrow=True)
    e = 15 + 15 * s
    for f in (-1, 0, 1):
        d.line([(X(e) + 2 * f, Y0 - 2), (X(e) + 5 * f, Y0 - 25), (X(e) + 17 * f, Y0 - 55)], color=OCHRE, lw=2)
d.text(X(15), Y0 - 38, "horizontal outflow, a few hundred m/s", size=14)
d.text(X(0), 58, "magnetic network", size=13)
d.text(X(30), 58, "magnetic network", size=13)
d.text(X(15), Y(7.2), "warm gas rises", size=13, color=RED)
d.line([(X(0), 26), (X(30), 26)], color=INK, lw=1)
for x in (0, 30):
    d.line([(X(x), 20), (X(x), 32)], color=INK, lw=1)
d.text(X(15), 14, "one supergranule, 30 Mm", size=14)
xa = X(0) - 42
d.line([(xa, Y0), (xa, Y(12))], lw=1)
for z in (0, 5, 10):
    d.line([(xa - 5, Y(z)), (xa, Y(z))], lw=1)
    d.text(xa - 9, Y(z), z, size=12, anchor="end")
d.text(8, Y(-1.6), "depth (Mm)", size=12, anchor="start")
d.text(X(15), Y(12) + 26, "Red arches: 30 granules of 1 Mm. Blue lines: cool downdrafts, merging with depth.", size=13)
d.save(__file__)
