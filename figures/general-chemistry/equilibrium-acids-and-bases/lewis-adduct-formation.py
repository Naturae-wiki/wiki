"""Two Lewis acid-base reactions with electron-pair arrows: ammonia with boron trifluoride, and hydroxide with
carbon dioxide. Used by content/general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases.md"""
import sys
from math import cos, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 350, font=14)
P = lambda deg, r=1.0: (r * cos(radians(deg)), r * sin(radians(deg)))


def pair(x, y, deg, d=13, color=INK):
    """Two dots, a lone pair, at distance d from (x, y) in direction deg (counterclockwise)."""
    ux, uy = cos(radians(deg)), -sin(radians(deg))
    for s in (-3, 3):
        fig.circle(x + d * ux - s * uy, y + d * uy + s * ux, 1.7, fill=color, stroke=color, width=0.5)


def plus(x, y):
    fig.text(x, y + 6, "+", size=20)


# row 1: NH3 + BF3 -> adduct
NH3 = [("N", 0, 0), ("H", *P(95)), ("H", *P(180)), ("H", *P(250))]
n = fig.molecule(NH3, [(0, 1, 1), (0, 2, "hash"), (0, 3, "wedge")], x=75, y=92, scale=36)
pair(*n[0], 0, 14, RED)
plus(148, n[0][1])
BF3 = [("B", 0, 0), ("F", *P(0)), ("F", *P(120)), ("F", *P(240))]
b = fig.molecule(BF3, [(0, 1, 1), (0, 2, 1), (0, 3, 1)], x=235, y=92, scale=38)
fig.curved(n[0][0] + 19, n[0][1] - 5, 160, 38, b[0][0] - 12, b[0][1] - 9)
fig.arrow(300, 92, 365, 92)
ADD = [("N", 0, 0), ("B", 1.15, 0), ("H", *P(110)), ("H", *P(180)), ("H", *P(250)),
       ("F", 1.15 + P(70)[0], P(70)[1]), ("F", 2.15, 0), ("F", 1.15 + P(290)[0], P(290)[1])]
a = fig.molecule(ADD, [(0, 1, 1), (0, 2, 1), (0, 3, "hash"), (0, 4, "wedge"), (1, 5, 1), (1, 6, "hash"),
                       (1, 7, "wedge")], x=460, y=92, scale=42, colors={})
fig.line(a[0][0] + 9.5, a[0][1], a[1][0] - 9.5, a[1][1], RED, 2.6)
fig.text(a[0][0] + 12, a[0][1] - 9, "+", size=13)
fig.text(a[1][0] - 13, a[1][1] - 9, "−", size=13)
fig.text(75, 162, "base: lone pair on N", color=INK)
fig.text(235, 162, "acid: empty 2p on B")
fig.text(460, 162, "adduct: new N–B bond")
fig.text(596, 88, "bond made by", size=13, color=RED)
fig.text(596, 105, "the N pair", size=13, color=RED)
fig.line(20, 180, 640, 180, width=0.6, dash="2 4")

# row 2: OH- + CO2 -> HCO3-
h = fig.molecule([("H", 0, 0), ("O", 1, 0)], [(0, 1, 1)], x=62, y=258, scale=36)
fig.text(h[1][0] + 12, h[1][1] - 9, "−", size=13)
pair(*h[1], 0, 14, RED)
pair(*h[1], 90)
pair(*h[1], 270)
plus(148, 258)
c = fig.molecule([("O", 0, 1.1), ("C", 0, 0), ("O", 0, -1.1)], [(0, 1, 2), (1, 2, 2)], x=235, y=258, scale=38)
for o, angs in ((c[0], (30, 150)), (c[2], (210, 330))):
    for g in angs:
        pair(*o, g)
fig.curved(h[1][0] + 20, h[1][1] - 5, 160, 212, c[1][0] - 10, c[1][1] - 7)
fig.curved(c[1][0] + 5, (c[0][1] + c[1][1]) / 2 + 2, 268, 238, c[0][0] + 11, c[0][1] + 4)
fig.arrow(300, 258, 365, 258)
BIC = [("C", 0, 0), ("O", *P(90, 1.05)), ("O", *P(330, 1.05)), ("O", *P(210, 1.05)), ("H", -1.8, -0.1)]
q = fig.molecule(BIC, [(0, 1, 1), (0, 2, 2), (0, 3, 1), (3, 4, 1)], x=455, y=258, scale=40)
(x1, y1), (x2, y2) = q[0], q[3]
d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
ux, uy = (x2 - x1) / d, (y2 - y1) / d
fig.line(x1 + 9.5 * ux, y1 + 9.5 * uy, x2 - 9.5 * ux, y2 - 9.5 * uy, RED, 2.6)
for g in (0, 90, 180):
    pair(*q[1], g)
fig.text(q[1][0] + 16, q[1][1] - 9, "−", size=13)
for g in (30, 270):
    pair(*q[2], g)
for g in (250, 330):
    pair(*q[3], g)
fig.text(62, 335, "base")
fig.text(235, 335, "acid: C accepts the pair")
fig.text(460, 335, "hydrogencarbonate")
fig.save(__file__)
