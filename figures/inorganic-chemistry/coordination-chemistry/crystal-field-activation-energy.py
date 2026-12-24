"""Change of crystal field energy when an octahedral complex loses one ligand and becomes a square pyramid.

Orbital energies in units of Dq (Delta_o = 10 Dq) are sums of one axial ligand and four ligands in the plane;
the number of electron pairs is kept. Used by
content/inorganic-chemistry/coordination-chemistry/ligand-substitution-reactions.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

# order: xz, yz, xy, z2, x2-y2 (t2g first, which is also the order of energy in the square pyramid)
AXIAL = [0.57, 0.57, -3.14, 5.14, -3.14]
PLANE = [-5.14, -5.14, 2.28, -4.28, 12.28]
SP = [a + b for a, b in zip(AXIAL, PLANE)]
OCT = [2 * a + b for a, b in zip(AXIAL, PLANE)]


def occupation(n, high):
    """Electrons in each orbital: high spin fills all five singly first, low spin the three t2g first."""
    order = list(range(5)) * 2 if high else [0, 1, 2] * 2 + [3, 4] * 2
    occ = [0] * 5
    for i in order[:n]:
        occ[i] += 1
    return occ


def change(n, high):
    return sum(o * (s - c) for o, s, c in zip(occupation(n, high), SP, OCT))


fig = Svg(660, 350, font=13)
X = lambda n: 100 + 50 * n
Y = lambda e: 185 - 30 * e
fig.text(330, 22, "Crystal field cost of losing one ligand, in units of Δ_o/10", 14, weight="bold")
fig.line(75, Y(0), 625, Y(0), INK, 1.2)
for e in (-4, -2, 0, 2, 4):
    fig.line(70, Y(e), 75, Y(e))
    fig.text(64, Y(e) + 5, str(e).replace("-", "−"), 13, anchor="end")
fig.line(75, Y(4.8), 75, Y(-4))
for n in range(11):
    e = change(n, True)
    fig.line(X(n) - 6, Y(0), X(n) - 6, Y(e), BLUE, 3)
    fig.circle(X(n) - 6, Y(e), 5, BLUE, BLUE)
    if 4 <= n <= 7:
        e = change(n, False)
        fig.line(X(n) + 8, Y(0), X(n) + 8, Y(e), RED, 3, "5 4")
        fig.rect(X(n) + 3, Y(e) - 5, 10, 10, "#ffffff", RED, 2)
    fig.text(X(n), 328, f"d^{{{n}}}", 14)
for n, s, y, hi, dx, c in ((3, "Cr^{3+}", 2, 1, -6, BLUE), (6, "Co^{3+}", 4, 0, 8, RED), (8, "Ni^{2+}", 2, 1, -6, BLUE),
                         (9, "Cu^{2+}", -3.14, 1, -6, BLUE)):
    fig.text(X(n) + dx, Y(y) + (-12 if y > 0 else 22), s, 13, c)
fig.circle(170, 48, 5, BLUE, BLUE)
fig.text(182, 53, "high spin, or only one choice", 13, BLUE, "start")
fig.rect(165, 67, 10, 10, "#ffffff", RED, 2)
fig.text(182, 77, "low spin", 13, RED, "start")
fig.text(88, Y(3.4), "slow", 13, anchor="start", italic=True)
fig.text(88, Y(-3.6), "fast", 13, anchor="start", italic=True)
fig.save(__file__)
