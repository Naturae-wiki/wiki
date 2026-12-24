"""The A-T and G-C base pairs with their hydrogen bonds, drawn as regular rings (schematic distances).

Used by content/biochemistry/biomolecules/nucleotides-and-nucleic-acids.md
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, RED, BLUE, GREEN

S = 31  # pixels per bond length
fig = Svg(660, 510)


def ring(n, r, start, cx=0.0, cy=0.0):
    return [(cx + r * cos((start + k * 360 / n) * pi / 180), cy + r * sin((start + k * 360 / n) * pi / 180))
            for k in range(n)]


def purine(six, two, n1):
    """Atoms N1 C2 N3 C4 C5 C6 N7 C8 N9 R, then the substituents on C6 and C2."""
    n1c, c6, c5, c4, n3, c2 = ring(6, 1.0, 0)
    # five-membered ring outside the edge C4-C5 (outward normal at 150 degrees)
    d = 0.866 + 0.5 / 0.7265
    p = ring(5, 0.8507, 150, d * cos(5 * pi / 6), d * sin(5 * pi / 6))
    c8, n9, n7 = p[0], p[1], p[4]
    r = (n9[0] - 0.45, n9[1] - 0.89)
    atoms = [(n1, *n1c), ("", *c2), ("N", *n3), ("", *c4), ("", *c5), ("", *c6),
             ("N", *n7), ("", *c8), ("N", *n9), ("R", *r), (six, 2 * c6[0], 2 * c6[1])]
    bonds = [(1, 2, 2), (2, 3, 1), (3, 4, 2), (4, 5, 1), (0, 1, 1), (4, 6, 1), (6, 7, 2), (7, 8, 1), (8, 3, 1), (8, 9, 1)]
    if two:   # guanine
        atoms.append((two, 2 * c2[0], 2 * c2[1]))
        bonds += [(5, 0, 1), (5, 10, 2), (1, 11, 1)]
    else:     # adenine
        bonds += [(5, 0, 2), (5, 10, 1)]
    return atoms, bonds


def pyrimidine(four, n3, methyl):
    """Atoms N1 C2 N3 C4 C5 C6, R, O2, substituent on C4, methyl."""
    c6, c5, c4, n3c, c2, n1 = ring(6, 1.0, 0)
    atoms = [("N", *n1), ("", *c2), (n3, *n3c), ("", *c4), ("", *c5), ("", *c6), ("R", 2 * n1[0], 2 * n1[1]),
             ("O", 2 * c2[0], 2 * c2[1]), (four, 2 * c4[0], 2 * c4[1])]
    bonds = [(0, 1, 1), (1, 2, 1), (4, 5, 2), (5, 0, 1), (3, 4, 1), (0, 6, 1), (1, 7, 2)]
    if methyl:
        atoms.append(("CH_3", 2 * c5[0], 2 * c5[1]))
        bonds += [(2, 3, 1), (3, 8, 2), (4, 9, 1)]
    else:
        bonds += [(2, 3, 2), (3, 8, 1)]
    return atoms, bonds


def place(mol, cx, cy):
    atoms, bonds = mol
    mx = (min(a[1] for a in atoms) + max(a[1] for a in atoms)) / 2
    my = (min(a[2] for a in atoms) + max(a[2] for a in atoms)) / 2
    return fig.molecule(atoms, bonds, x=cx + mx * S, y=cy - my * S, scale=S)


def pair(cy, left, right, names, hbonds, note):
    cx1, cx2 = 235, 415
    place(left, cx1, cy)
    place(right, cx2, cy)
    for row, donor in hbonds:     # row: 1 top, 0 middle, -1 bottom; donor "l" or "r"
        y = cy - row * 1.732 * S
        x1, x2 = cx1 + S + 9, cx2 - S - 9
        two = row != 0            # the amino groups carry a second H, written outside the bond
        if donor == "l":
            h = x1 + 24
            fig.line(x1 + 1, y, h - 7, y)
            fig.text(h, y + 5, "H", size=15)
            fig.line(h + 9, y, x2 - 2, y, RED, 2, "3 5")
        else:
            h = x2 - 24
            fig.line(h + 7, y, x2 - 1, y)
            fig.text(h, y + 5, "H", size=15)
            fig.line(x1 + 2, y, h - 9, y, RED, 2, "3 5")
        if two:                   # second H of the amino group
            nx = cx1 + S if donor == "l" else cx2 - S
            s = -1 if row == 1 else 1
            fig.line(nx, y + s * 9, nx, y + s * 17)
            fig.text(nx, y + s * 17 + (-2 if s < 0 else 13), "H", size=15)
    fig.text(75, cy - 20, names[0], size=16, color=BLUE, weight="bold")
    fig.text(75, cy, "purine", size=13)
    fig.text(585, cy - 20, names[1], size=16, color=GREEN, weight="bold")
    fig.text(585, cy, "pyrimidine", size=13)
    fig.text(330, cy + 112, note, size=14, color=RED)


pair(118, purine("N", None, "N"), pyrimidine("O", "N", True), ("Adenine", "Thymine"),
     [(1, "l"), (0, "r")], "A·T: two hydrogen bonds (dashed)")
pair(355, purine("O", "N", "N"), pyrimidine("N", "N", False), ("Guanine", "Cytosine"),
     [(1, "r"), (0, "l"), (-1, "l")], "G·C: three hydrogen bonds")
fig.text(330, 492, "R: carbon C1′ of deoxyribose", size=13)
fig.save(__file__)
