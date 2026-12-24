"""Building the Lewis structure of ethanenitrile step by step, and three species that break the octet rule.

The electron count of each drawing is computed from its bonds and dots and checked against the valence electrons.
Used by content/general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures.md
"""
import sys
from math import cos, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import BLUE, GREEN, INK, RED, Svg

VALENCE = {"H": 1, "B": 3, "C": 4, "N": 5, "O": 6, "F": 7, "Cl": 7, "I": 7}
fig = Svg(660, 420)


def lewis(atoms, bonds, dots, x, y, scale, charge=0, partial=False):
    """dots: {atom: [(angle in degrees, number of electrons)]}. Returns positions and shell counts."""
    pos = fig.molecule(atoms, bonds, x=x, y=y, scale=scale, size=17)
    shell = [0] * len(atoms)
    for i, j, k in bonds:
        shell[i] += 2 * k
        shell[j] += 2 * k
    used = 2 * sum(k for *_, k in bonds)
    for i, groups in dots.items():
        for angle, n in groups:
            a = radians(angle)
            r = 14 if atoms[i][0] != "Cl" or abs(sin(a)) > 0.7 else 17
            cx, cy = pos[i][0] + r * cos(a), pos[i][1] - r * sin(a)
            for s in ((-1, 1) if n == 2 else (0,)):
                fig.circle(cx - s * 4 * sin(a), cy - s * 4 * cos(a), 2.1, fill=BLUE, stroke="none", width=0)
            shell[i] += n
            used += n
    available = sum(VALENCE[a[0]] for a in atoms) - charge
    assert used == available or partial, (used, available)
    return pos, shell, used, available


NITRILE = [("H", -1, 0), ("C", 0, 0), ("H", 0, 1), ("H", 0, -1), ("C", 1, 0), ("N", 2.1, 0)]
BONDS = [(0, 1, 1), (1, 2, 1), (1, 3, 1), (1, 4, 1), (4, 5, 1)]
fig.text(330, 24, "Ethanenitrile, CH_3CN: 16 valence electrons", weight="bold")
steps = [("1. Skeleton of single bonds", BONDS, {}, True),
         ("2. Lone pairs on the end atom", BONDS, {5: [(90, 2), (0, 2), (-90, 2)]}, False),
         ("3. Two lone pairs become bonds", BONDS[:4] + [(4, 5, 3)], {5: [(0, 2)]}, False)]
for k, (title, bonds, dots, partial) in enumerate(steps):
    x = 112 + 218 * k
    fig.text(x, 52, title, 13)
    pos, shell, used, available = lewis(NITRILE, bonds, dots, x, 120, 44, partial=partial)
    fig.text(x, 192, f"{used} electrons placed, {available - used} left", 13)
    ok = shell[4] == 8 and shell[5] == 8
    fig.text(x, 211, f"middle C: {shell[4]}, N: {shell[5]}", 13, GREEN if ok else RED)
    if k < 2:
        fig.arrow(x + 98, 120, x + 120, 120)
fig.line(20, 232, 640, 232, INK, 0.8)
fig.text(330, 256, "Three ways of missing the octet", weight="bold")
CASES = [
    ("Odd number: nitrogen monoxide", [("N", 0, 0), ("O", 1, 0)], [(0, 1, 2)],
     {0: [(135, 2), (225, 1)], 1: [(45, 2), (-45, 2)]}, 0, 0, "N"),
    ("Too few: boron trifluoride", [("B", 0, 0), ("F", 0, 1), ("F", -0.87, -0.5), ("F", 0.87, -0.5)],
     [(0, 1, 1), (0, 2, 1), (0, 3, 1)],
     {1: [(0, 2), (90, 2), (180, 2)], 2: [(120, 2), (210, 2), (300, 2)], 3: [(60, 2), (-30, 2), (240, 2)]}, 0, 0, "B"),
    ("More than eight: ICl_2^−", [("Cl", -1.15, 0), ("I", 0, 0), ("Cl", 1.15, 0)], [(0, 1, 1), (1, 2, 1)],
     {0: [(90, 2), (180, 2), (270, 2)], 1: [(45, 2), (135, 2), (270, 2)], 2: [(90, 2), (0, 2), (270, 2)]}, -1, 1, "I"),
]
for k, (title, atoms, bonds, dots, charge, centre, name) in enumerate(CASES):
    x = 112 + 218 * k
    fig.text(x, 280, title, 13)
    pos, shell, used, available = lewis(atoms, bonds, dots, x, 338, 46, charge)
    if charge:
        for s in (-1, 1):
            fig.path([(x + s * 74, 312), (x + s * 80, 312), (x + s * 80, 364), (x + s * 74, 364)], width=1.4)
        fig.text(x + 88, 318, "−", 16)
    fig.text(x, 407, f"{used} electrons in all, {shell[centre]} around {name}", 13, RED)
fig.save(__file__)
