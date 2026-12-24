"""Oxidation levels linking primary, secondary and tertiary alcohols with aldehydes, ketones and carboxylic acids, with the
oxidation number of the reacting carbon and typical reagents for each move.
Used by organic-chemistry/functional-group-chemistry/organic-oxidations-and-reductions."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 500)
S = 38
XA, XB, XC = 90, 330, 575
ox = dict(color=RED, width=2)
red = dict(color=BLUE, width=2, dash="6 4")


def alcohol(x, y, a, b):
    """C with OH up and three other groups; a, b are the groups besides R."""
    fig.molecule([("", 0, 0), ("OH", 0, 1), ("<R", -0.95, -0.2), (a, 0.95, -0.2), (b, 0, -0.95)],
                 [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)], x, y, scale=S)


def carbonyl(x, y, a):
    fig.molecule([("", 0, 0), ("O", 0, 1), ("<R", -0.87, -0.5), (a, 0.87, -0.5)],
                 [(0, 1, 2), (0, 2, 1), (0, 3, 1)], x, y, scale=S)


def number(x, y, name, n):
    fig.text(x, y, name, 13)
    fig.text(x, y + 18, f"C: {n}", 14, weight="bold")


for x, s in ((XA, "one C–O bond"), (XB, "two C–O bonds"), (XC, "three C–O bonds")):
    fig.text(x, 22, s, 14, weight="bold")

y = 90
alcohol(XA, y, "H", "H")
carbonyl(XB, y, "H")
carbonyl(XC, y, "OH")
number(XA, y + 62, "primary alcohol", "−1")
number(XB, y + 62, "aldehyde", "+1")
number(XC, y + 62, "carboxylic acid", "+3")
fig.arrow(150, y - 10, 272, y - 10, **ox)
fig.text(211, y - 36, "Swern or", 13, RED)
fig.text(211, y - 20, "Dess–Martin", 13, RED)
fig.arrow(272, y + 10, 150, y + 10, **red)
fig.text(211, y + 30, "NaBH_4", 13, BLUE)
fig.arrow(390, y, 512, y, **ox)
fig.text(451, y - 26, "Cr(VI) or", 13, RED)
fig.text(451, y - 10, "MnO_4^−, water", 13, RED)
yy = y + 98
fig.line(XC, yy - 8, XC, yy + 8, BLUE, 2, "6 4")
fig.line(XC, yy + 8, XA, yy + 8, BLUE, 2, "6 4")
fig.arrow(XA, yy + 8, XA, yy - 12, color=BLUE, width=2)
fig.text(XB, yy + 28, "LiAlH_4, through the aldehyde, which is reduced faster", 13, BLUE)
fig.line(14, 230, 646, 230, "#d0c7ba", 1)

y = 285
alcohol(XA, y, "R", "H")
carbonyl(XB, y, "R")
number(XA, y + 62, "secondary alcohol", "0")
number(XB, y + 62, "ketone", "+2")
fig.arrow(150, y - 10, 272, y - 10, **ox)
fig.text(211, y - 20, "any of the above", 13, RED)
fig.arrow(272, y + 10, 150, y + 10, **red)
fig.text(211, y + 30, "NaBH_4, LiAlH_4", 13, BLUE)
fig.text(400, y - 2, "stops: no hydrogen left on this carbon", 13, anchor="start")
fig.line(14, 376, 646, 376, "#d0c7ba", 1)

y = 428
alcohol(XA, y, "R", "R")
fig.text(170, y - 6, "tertiary alcohol, C: +1", 13, anchor="start")
fig.text(170, y + 12, "not oxidised in this way: no hydrogen on this carbon", 13, anchor="start")
fig.arrow(170, 486, 206, 486, **ox)
fig.text(212, 491, "oxidation", 13, RED, "start")
fig.arrow(306, 486, 342, 486, **red)
fig.text(348, 491, "reduction", 13, BLUE, "start")
fig.save(__file__)
