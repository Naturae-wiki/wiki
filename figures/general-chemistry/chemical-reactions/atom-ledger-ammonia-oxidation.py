"""Particle picture of 4 NH3 + 5 O2 -> 4 NO + 6 H2O with the atom count of each side.

The atoms are counted from the drawn molecules, and the script stops if the two sides differ.
Used in content/general-chemistry/chemical-reactions/chemical-equations.md
"""
import sys
from collections import Counter
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 300)
R = {"N": 12, "O": 11, "H": 6.5}


def atom(kind, x, y):
    if kind == "H":
        fig.circle(x, y, R["H"], fill="#ffffff", stroke=INK, width=1.3)
        return
    fig.circle(x, y, R[kind], fill=BLUE if kind == "N" else RED, stroke="none")
    fig.text(x, y + 4.6, kind, 13, "#ffffff", weight="bold")


def ammonia(x, y):
    for a in (90, 210, 330):
        atom("H", x + 17 * cos(a * pi / 180), y + 17 * sin(a * pi / 180))
    atom("N", x, y)
    return "NHHH"


def oxygen(x, y):
    atom("O", x - 10, y)
    atom("O", x + 10, y)
    return "OO"


def nitric_oxide(x, y):
    atom("N", x - 10, y)
    atom("O", x + 10, y)
    return "NO"


def water(x, y):
    for a in (38, 142):
        atom("H", x + 15 * cos(a * pi / 180), y + 15 * sin(a * pi / 180))
    atom("O", x, y)
    return "OHH"


left, right = Counter(), Counter()
for draw, n, x0, dx, y, side in ((ammonia, 4, 60, 64, 82, left), (oxygen, 5, 48, 55, 152, left),
                                 (nitric_oxide, 4, 418, 60, 82, right), (water, 6, 392, 46, 148, right)):
    for k in range(n):
        side.update(draw(x0 + k * dx, y))
assert left == right

fig.text(157, 32, "4 NH_3 + 5 O_2", 17, weight="bold")
fig.arrow(308, 115, 350, 115, width=2)
fig.text(507, 32, "4 NO + 6 H_2O", 17, weight="bold")
fig.line(20, 188, 640, 188, "#b9b0a0", 1)
for y, el, a, b in ((214, "N", "4 × 1", "4 × 1"), (240, "O", "5 × 2", "4 × 1 + 6 × 1"),
                    (266, "H", "4 × 3", "6 × 2")):
    fig.text(157, y, f"{a} = {left[el]}", 14)
    fig.text(329, y, f"{el} atoms", 14, weight="bold")
    fig.text(507, y, f"{b} = {right[el]}", 14)
fig.text(330, 291, "molecules: 9 on the left, 10 on the right", 13, italic=True)
fig.save(__file__)
