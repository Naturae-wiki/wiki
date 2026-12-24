"""Parallel pathways in acid from a carbonyl compound to an acetal (upper row) and to an imine (lower row): addition,
loss of water helped by the lone pair of O or N, and last step.
Used by organic-chemistry/functional-group-chemistry/acetals-and-imines."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 420)
S = 40


def carbonyl(x, y, atom, charge="", tail=None):
    """R2C=X with an optional R' on X."""
    atoms = [("", 0, 0), ("<R", -0.6, 0.75), ("<R", -0.6, -0.75), (atom, 1.05, 0)]
    bonds = [(0, 1, 1), (0, 2, 1), (0, 3, 2)]
    if tail:
        atoms.append((tail, 1.65, 0.78))
        bonds.append((3, 4, 1))
    p = fig.molecule(atoms, bonds, x, y, scale=S)
    if charge:
        fig.text(p[3][0] - 2, p[3][1] - 11, charge, 16, RED, weight="bold")
    return p


def tetra(x, y, up, right):
    return fig.molecule([("", 0, 0), ("<R", -0.85, 0.35), ("<R", -0.6, -0.8), (up, 0.2, 1.05), (right, 1.05, -0.25)],
                        [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)], x, y, scale=S)


def leaving(p):
    """Lone pair of the neighbour forms the double bond, water leaves."""
    (cx, cy), (ux, uy), (rx, ry) = p[0], p[3], p[4]
    for s in (-3.2, 3.2):
        fig.circle(rx + s, ry + 13, 1.7, BLUE, BLUE, 0.5)
    mx, my = (cx + rx) / 2, (cy + ry) / 2
    fig.curved(rx - 4, ry + 18, mx + 2, my + 38, mx, my + 6)
    bx, by = (cx + ux) / 2, (cy + uy) / 2
    fig.curved(bx - 3, by, ux - 34, by - 4, ux - 10, uy - 1)


def step(x1, y, x2, above, below=""):
    fig.equilibrium(x1, y, x2)
    fig.text((x1 + x2) / 2, y - 12, above, 13)
    fig.text((x1 + x2) / 2, y + 22, below, 13)


for y, title, n in ((110, "Alcohol: acetal", "O"), (300, "Primary amine: imine", "N")):
    fig.text(14, y - 84, title, 14, anchor="start", weight="bold")
    carbonyl(45, y, "O")
    p = tetra(222, y, "OH_2^+", "OR'" if n == "O" else "NHR'")
    leaving(p)
    step(92, y, 160, "+ R'OH" if n == "O" else "+ R'NH_2", "+ H^+")
    step(284, y, 342, "− H_2O")
    if n == "O":
        carbonyl(398, y, "O", "+", "R'")
        step(452, y, 518, "+ R'OH", "− H^+")
        tetra(588, y, "OR'", "OR'")
        names = ("carbonyl", "protonated", "hemiacetal", "oxocarbenium ion", "acetal")
    else:
        carbonyl(398, y, "NH", "+", "R'")
        step(462, y, 518, "− H^+")
        carbonyl(588, y, "N", "", "R'")
        names = ("carbonyl", "protonated", "hemiaminal", "iminium ion", "imine")
    fig.text(45, y + 62, names[0], 13)
    fig.text(222, y + 62, names[1], 13)
    fig.text(222, y + 78, names[2], 13)
    fig.text(398, y + 62, names[3], 13)
    fig.text(588, y + 62, names[4], 13, weight="bold")
fig.line(14, 202, 646, 202, "#d0c7ba", 1)
fig.text(330, 410, "In both rows a lone pair on the neighbouring atom pushes water out.", 13, italic=True)
fig.save(__file__)
