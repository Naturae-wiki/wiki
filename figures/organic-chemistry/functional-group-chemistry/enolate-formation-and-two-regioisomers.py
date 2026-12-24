"""Formation of an enolate, its two resonance forms and attack through carbon on an alkyl halide; kinetic and
thermodynamic enolates of 2-methylcyclohexanone.
Used by organic-chemistry/functional-group-chemistry/enols-and-enolates."""
import sys
from math import cos, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 420)
S = 42


def dots(x, y):
    for s in (-3.2, 3.2):
        fig.circle(x + s, y, 1.7, BLUE, BLUE, 0.5)


y = 105
fig.text(14, 24, "One anion, two resonance forms: carbon attacks the alkyl halide", 14, anchor="start", weight="bold")
A = [("", 0, 0), ("O", 0, 1.05), ("<R", -0.87, -0.5)]
a = fig.molecule(A + [("CH_2", 0.95, -0.5)], [(0, 1, 2), (0, 2, 1), (0, 3, 1)], 90, y, scale=S)
fig.text(a[3][0] + 1, a[3][1] - 17, "−", 16, RED, weight="bold")
dots(a[3][0] + 1, a[3][1] - 11)
fig.arrow(165, y, 215, y, both=True)
b = fig.molecule([("", 0, 0), ("O^−", 0, 1.05), ("<R", -0.87, -0.5), ("CH_2", 0.95, -0.5)],
                 [(0, 1, 1), (0, 2, 1), (0, 3, 2)], 280, y, scale=S)
dots(b[1][0], b[1][1] - 13)
fig.curved(b[1][0] - 7, b[1][1] - 16, b[1][0] - 38, b[1][1] + 8, b[0][0] - 5, (b[0][1] + b[1][1]) / 2)
c = fig.molecule([("<H_3C", 0, 0), ("X", 1.1, 0)], [(0, 1, 1)], 412, y + 58, scale=S)
mx, my = (b[0][0] + b[3][0]) / 2, (b[0][1] + b[3][1]) / 2
fig.curved(mx - 4, my + 8, mx + 26, my + 58, c[0][0] - 42, c[0][1] - 1)
fig.curved((c[0][0] + c[1][0]) / 2, c[0][1] - 4, c[1][0] - 6, c[0][1] - 32, c[1][0] + 1, c[0][1] - 11)
fig.arrow(450, y, 500, y)
fig.molecule(A + [("", 0.87, -0.5), ("CH_3", 1.74, 0)], [(0, 1, 2), (0, 2, 1), (0, 3, 1), (3, 4, 1)], 570, y, scale=S)
fig.text(570, y + 62, "+  X^−", 15)
fig.line(14, 194, 646, 194, "#d0c7ba", 1)
fig.text(14, 218, "Two enolates from 2-methylcyclohexanone", 14, anchor="start", weight="bold")
R = [("", cos(radians(90 - 60 * k)), sin(radians(90 - 60 * k))) for k in range(6)]


def ring(x, dbl, o="O^−", co=1):
    bonds = [(k, (k + 1) % 6, 2 if (k, (k + 1) % 6) == dbl else 1) for k in range(6)] + [(0, 6, co), (1, 7, 1)]
    fig.molecule(R + [(o, 0, 2.05), ("", 1.74, 1.0)], bonds, x, 305, scale=34)


ring(110, (5, 0))
ring(330, None, "O", 2)
ring(550, (0, 1))
fig.arrow(270, 305, 180, 305)
fig.arrow(395, 305, 485, 305)
fig.text(225, 290, "bulky base", 13)
fig.text(225, 326, "cold", 13)
fig.text(440, 290, "weaker base", 13)
fig.text(440, 326, "warm", 13)
for x, s, t in ((110, "kinetic enolate", "less substituted C=C, formed faster"),
                (550, "thermodynamic enolate", "more substituted C=C, more stable")):
    fig.text(x, 384, s, 14, BLUE, weight="bold")
    fig.text(x + (24 if x < 300 else -20), 404, t, 13)
fig.save(__file__)
