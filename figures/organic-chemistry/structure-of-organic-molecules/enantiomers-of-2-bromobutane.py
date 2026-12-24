"""Left: the two enantiomers of 2-bromobutane as mirror images, with priorities and the R/S sense of rotation.
Right: specific rotation of a mixture against its content of the R form, computed from the pure value 23.1.
Used by organic-chemistry/structure-of-organic-molecules/chirality-and-enantiomers."""
import sys
from math import atan2, cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 330)
S = 62
BONDS = [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, "hash")]


def half(x, y, mirror, color):
    """mirror = 1 draws R, -1 its mirror image S; hydrogen points away from the reader."""
    m = mirror
    atoms = [("", 0, 0), ("Br", 0, 1), ("C_2H_5" if m > 0 else "<C_2H_5", 0.87 * m, -0.5),
             ("<H_3C" if m > 0 else "CH_3", -0.87 * m, -0.5), ("H", 0, -0.95)]
    p = fig.molecule(atoms, BONDS, x, y, scale=S)
    cx, cy = p[0]
    fig.text(cx + 22 * m, p[1][1] + 1, "1", 14, color, weight="bold")
    fig.text(p[2][0] + 8 * m, p[2][1] - 14, "2", 14, color, weight="bold")
    fig.text(p[3][0] - 8 * m, p[3][1] - 14, "3", 14, color, weight="bold")
    fig.text(cx + 16, p[4][1] + 5, "4", 14, color, weight="bold")
    r = 30
    arc = [(cx + m * r * cos(a), cy - r * sin(a)) for a in [(68 - 5 * k) * pi / 180 for k in range(41)]]
    fig.path(arc[:-1], color, 2, "5 3")
    (x1, y1), (x2, y2) = arc[-3], arc[-1]
    fig._head(x2, y2, atan2(y2 - y1, x2 - x1), color, 9)


fig.text(205, 22, "2-Bromobutane and its mirror image", weight="bold")
half(102, 150, 1, RED)
half(308, 150, -1, BLUE)
fig.line(205, 48, 205, 250, "#8d857a", 1.4, "7 5")
fig.text(205, 266, "mirror", 13, italic=True)
fig.text(102, 264, "R, clockwise", 15, RED, weight="bold")
fig.text(308, 264, "S, anticlockwise", 15, BLUE, weight="bold")
fig.text(102, 288, "specific rotation −23.1", 13)
fig.text(308, 288, "specific rotation +23.1", 13)
fig.text(205, 314, "The H atom (hashed bond) points away from the reader.", 13, italic=True)

# graph: [alpha] = 23.1 (1 - 2 x)
x0, x1, ytop, ybot = 480, 640, 60, 250


def X(f):
    return x0 + (x1 - x0) * f


def Y(a):
    return (ytop + ybot) / 2 - a / 25 * (ybot - ytop) / 2


fig.text(556, 22, "Mixtures", weight="bold")
fig.line(x0, ytop, x0, ybot)
fig.line(x0, Y(0), x1, Y(0), "#8d857a", 1.2, "3 3")
fig.line(x0, ybot, x1, ybot)
for a in (-20, 0, 20):
    fig.line(x0 - 4, Y(a), x0, Y(a))
    fig.text(x0 - 8, Y(a) + 5, f"{a:+d}".replace("-", "−") if a else "0", 13, anchor="end")
for f in (0, 0.5, 1):
    fig.line(X(f), ybot, X(f), ybot + 4)
    fig.text(X(f), ybot + 19, f"{100 * f:.0f}", 13)
fig.path([(X(f), Y(23.1 * (1 - 2 * f))) for f in (0, 1)], INK, 2.2)
fig.circle(X(0.5), Y(0), 4, INK)
fig.text(X(0.5) + 6, Y(0) - 10, "racemic", 13, anchor="start")
xr = (1 + 13.85 / 23.1) / 2
fig.circle(X(xr), Y(-13.85), 4.5, RED, RED)
fig.text(X(xr) - 9, Y(-13.85) + 12, "80% R", 13, RED, "end")
fig.text(560, 288, "R form, % of molecules", 13)
fig.text(560, 48, "specific rotation", 13)
fig.save(__file__)
