"""Resonance forms of aniline (donor, lone pair pushed into the ring) and of benzaldehyde (acceptor, ring pair
pulled out), with the curved arrows from each form to the next; the charge lands on ortho and para carbons.
Used by organic-chemistry/structure-of-organic-molecules/electronic-effects-in-organic-molecules."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 510)
S = 42
RING = [("", 0, 1), ("", 0.87, 0.5), ("", 0.87, -0.5), ("", 0, -1), ("", -0.87, -0.5), ("", -0.87, 0.5)]
XS = (100, 325, 550)
DOUBLES = ((0, 2, 4), (2, 4), (1, 4))     # ring bonds i to i+1 that are double in the three forms


def draw(x, y, n, extra, extra_bonds):
    """Ring centred on (x, y) in form n; returns a function from bond units to pixels."""
    bonds = [(i, (i + 1) % 6, 2 if i in DOUBLES[n] else 1) for i in range(6)]
    top = max(a[2] for a in extra)
    fig.molecule(RING + extra, bonds + extra_bonds, x,
                 y - (top - 1) / 2 * S, scale=S)
    return lambda u, v: (x + u * S, y - v * S)


def push(U, *pts):
    fig.curved(*(c for p in pts for c in U(*p)), color=RED)


def dot(U, *pts, color=INK):
    for p in pts:
        fig.circle(*U(*p), 1.6, color, color, 0.5)


fig.text(330, 20, "Donor (+M): aniline pushes electron density into the ring", weight="bold")
Y = 158
for n, x in enumerate(XS):
    U = draw(x, Y, n, [("NH_2" if n == 0 else "NH_2^+", 0, 2)], [(0, 6, 1 if n == 0 else 2)])
    if n == 0:
        dot(U, (-0.25, 1.93), (-0.25, 2.07), color=BLUE)
        push(U, (-0.36, 1.97), (-0.8, 1.6), (-0.07, 1.45))
        push(U, (0.5, 0.87), (1.05, 1.25), (0.97, 0.62))
    if n == 1:
        dot(U, (1.02, 0.68), (1.1, 0.55), color=BLUE)
        fig.text(U(1.3, 0)[0], U(0, 0.68)[1], "−", 20, BLUE, weight="bold")
        push(U, (1.13, 0.45), (1.5, 0.05), (0.93, 0))
        push(U, (0.5, -0.87), (0.6, -1.4), (0.07, -1.09))
    if n == 2:
        dot(U, (-0.07, -1.15), (0.07, -1.15), color=BLUE)
        fig.text(U(0.36, 0)[0], U(0, -1.32)[1], "−", 20, BLUE, weight="bold")
    if n < 2:
        fig.arrow(x + 82, Y, x + 146, Y, both=True)

fig.line(20, 254, 640, 254, "#b9b0a4", 1)
fig.text(330, 280, "Acceptor (−M): the CHO group of benzaldehyde pulls it out", weight="bold")
Y = 418
for n, x in enumerate(XS):
    U = draw(x, Y, n, [("", 0, 2), ("O" if n == 0 else "O^−", 0.87, 2.5)],
             [(0, 6, 1 if n == 0 else 2), (6, 7, 2 if n == 0 else 1)])
    if n == 0:
        push(U, (0.5, 0.87), (0.8, 1.5), (0.08, 1.5))
        push(U, (0.4, 2.36), (0.3, 2.95), (0.68, 2.72))
    if n == 1:
        fig.text(U(1.2, 0)[0], U(0, 0.52)[1], "+", 20, RED, weight="bold")
        push(U, (0.5, -0.87), (1.4, -0.85), (0.95, -0.05))
    if n == 2:
        fig.text(U(0, 0)[0], U(0, -1.42)[1], "+", 20, RED, weight="bold")
    if n < 2:
        fig.arrow(x + 82, Y, x + 146, Y, both=True)
for x, t in zip(XS, ("main form", "charge on an ortho C", "charge on the para C")):
    fig.text(x, 238, t, 13, italic=True)
    fig.text(x, 498, t, 13, italic=True)
fig.save(__file__)
