"""Bond dipoles added as vectors: carbon dioxide, boron trifluoride, water, ammonia, the two 1,2-dichloroethenes,
and the resultant of two equal bond dipoles as a function of the bond angle.

Arrows go from the negative to the positive end. The curve is 2 mu_b cos(theta/2), with mu_b from water.
Used by content/general-chemistry/chemical-bonding/molecular-polarity.md
"""
import sys
from math import cos, hypot, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import BLUE, GREEN, INK, RED, Svg

fig = Svg(660, 470)


def bond_arrow(a, b, side=1, length=30, off=10):
    """Bond dipole drawn beside the bond, from the negative atom a to the positive atom b."""
    d = hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    mx, my = (a[0] + b[0]) / 2 - uy * off * side, (a[1] + b[1]) / 2 + ux * off * side
    fig.arrow(mx - ux * length / 2, my - uy * length / 2, mx + ux * length / 2, my + uy * length / 2, RED, 1.8)


def net(x, y1, y2, label="", anchor="start"):
    fig.arrow(x, y1, x, y2, BLUE, 4)
    if label:
        fig.text(x + (9 if anchor == "start" else -9), (y1 + y2) / 2 + 5, label, 13, BLUE, anchor, weight="bold")


for x, name in ((90, "CO_2"), (250, "BF_3"), (410, "H_2O"), (570, "NH_3")):
    fig.text(x, 24, name, 15, weight="bold")
p = fig.molecule([("O", -1, 0), ("C", 0, 0), ("O", 1, 0)], [(0, 1, 2), (1, 2, 2)], x=90, y=95, scale=54)
bond_arrow(p[0], p[1], -1)
bond_arrow(p[2], p[1], 1)
p = fig.molecule([("B", 0, 0), ("F", 0, 1), ("F", -0.866, -0.5), ("F", 0.866, -0.5)], [(0, 1, 1), (0, 2, 1), (0, 3, 1)],
                 x=250, y=92, scale=50)
for k in (1, 2, 3):
    bond_arrow(p[k], p[0], 1, 26)
h = radians(104.5 / 2)
p = fig.molecule([("O", 0, 0), ("H", -sin(h), -cos(h)), ("H", sin(h), -cos(h))], [(0, 1, 1), (0, 2, 1)], x=410, y=82, scale=54)
bond_arrow(p[0], p[1], 1)
bond_arrow(p[0], p[2], -1)
net(410, 90, 140)
fig.text(410, 157, "1.85 D", 13, BLUE, weight="bold")
p = fig.molecule([("N", 0, 0), ("H", -0.93, -0.37), ("H", 0.12, -0.75), ("H", 0.93, -0.37)],
                 [(0, 1, 1), (0, 2, "wedge"), (0, 3, "hash")], x=562, y=82, scale=52)
bond_arrow(p[0], p[1], 1)
bond_arrow(p[0], p[2], -1, 24, 13)
bond_arrow(p[0], p[3], -1)
net(632, 62, 112)
fig.text(622, 136, "1.47 D", 13, BLUE, weight="bold")
for x, t in ((90, "sum: zero"), (250, "sum: zero"), (410, "sum: toward the H side"), (570, "sum: toward the H side")):
    fig.text(x, 178, t, 13)
fig.arrow(120, 204, 152, 204, RED, 1.8)
fig.text(160, 209, "bond dipole, from − to +", 13, RED, "start")
fig.arrow(372, 204, 408, 204, BLUE, 4)
fig.text(416, 209, "dipole of the molecule", 13, BLUE, "start")
fig.line(10, 224, 650, 224, INK, 0.8)

MU = 1.85 / (2 * cos(h))
X = lambda a: 60 + (a - 60) * 2.2
Y = lambda m: 420 - m * 58
fig.line(X(60), Y(0), X(184), Y(0))
fig.line(X(60), Y(0), X(60), Y(2.8))
for a in (60, 90, 120, 150, 180):
    fig.line(X(a), Y(0), X(a), Y(0) + 5)
    fig.text(X(a), Y(0) + 19, f"{a}°", 13)
for m in (0, 1, 2):
    fig.line(X(60) - 5, Y(m), X(60), Y(m))
    fig.text(X(60) - 9, Y(m) + 5, str(m), 13, anchor="end")
fig.text(X(63), 254, "resultant of two equal bond dipoles / D", 13, anchor="start")
fig.text(X(120), 458, "angle between the bonds", 13)
fig.path([(X(a), Y(2 * MU * cos(radians(a / 2)))) for a in range(60, 181, 3)], GREEN, 2.2)
fig.circle(X(104.5), Y(1.85), 4.5, fill=INK)
fig.text(X(104.5) + 9, Y(1.85) - 5, "water: 104.5°, 1.85 D", 13, anchor="start")
fig.circle(X(180), Y(0), 4.5, fill=INK)
fig.text(X(186), Y(0.85), "linear: zero", 13, anchor="end")

ATOMS = [("", -0.5, 0), ("", 0.5, 0)]
for x, name, right, note in ((430, "cis", 1, "polar"), (580, "trans", -1, "dipole zero")):
    atoms = ATOMS + [("Cl", -1.0, 0.87), ("Cl", 1.0, 0.87 * right), ("H", -1.0, -0.87), ("H", 1.0, -0.87 * right)]
    p = fig.molecule(atoms, [(0, 1, 2), (0, 2, 1), (1, 3, 1), (0, 4, 1), (1, 5, 1)], x=x, y=338, scale=44)
    bond_arrow(p[2], p[0], 1, 24)
    bond_arrow(p[3], p[1], -right, 24)
    fig.text(x, 442, note, 13)
fig.text(430, 254, "cis-1,2-", 13)
fig.text(430, 271, "dichloroethene", 13)
fig.text(580, 254, "trans-1,2-", 13)
fig.text(580, 271, "dichloroethene", 13)
net(430, 350, 398)
fig.save(__file__)
