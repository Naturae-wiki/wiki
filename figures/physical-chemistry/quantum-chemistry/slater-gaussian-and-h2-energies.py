"""Left: hydrogen 1s orbital (Slater function, zeta = 1) and its STO-1G and STO-3G expansions.
Right: Hartree-Fock energy of H2 at 1.4 bohr in four basis sets of s Gaussians (own integral code).
Used by physical-chemistry/quantum-chemistry/roothaan-equations-and-basis-sets.
"""
import sys
from math import exp, pi
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

STO3G = [(2.227661, 0.154329), (0.405771, 0.535328), (0.109818, 0.444635)]


def gauss(terms, r):
    return sum(c * (2 * a / pi) ** 0.75 * exp(-a * r * r) for a, c in terms)


curves = [(lambda r: exp(-r) / pi ** 0.5, INK, None, 2),
          (lambda r: gauss(STO3G, r), RED, "7 4", 2),
          (lambda r: gauss([(0.27095, 1)], r), BLUE, "2 4", 2.2)]

fig = Svg(660, 330)
X, Y = lambda r: 58 + 66 * r, lambda f: 280 - 380 * f
fig.text(180, 22, "One orbital, three functions", weight="bold")
fig.line(X(0), Y(0), X(4), Y(0))
fig.line(X(0), Y(0), X(0), Y(0.6))
for r in range(5):
    fig.line(X(r), Y(0), X(r), Y(0) + 5)
    fig.text(X(r), Y(0) + 20, str(r), 13)
for f in (0, 0.2, 0.4, 0.6):
    fig.line(X(0) - 5, Y(f), X(0), Y(f))
    fig.text(X(0) - 9, Y(f) + 5, f"{f:g}", 13, anchor="end")
fig.text(190, 320, "distance r from the nucleus, in bohr", 13)
fig.text(24, 45, "φ", 14, italic=True)
for f, col, dash, w in curves:
    fig.path([(X(4 * (k / 70) ** 1.5), Y(f(4 * (k / 70) ** 1.5))) for k in range(71)], col, w, dash)
for k, (lab, col, dash) in enumerate((("Slater function", INK, None), ("three Gaussians", RED, "7 4"),
                                      ("one Gaussian", BLUE, "2 4"))):
    y = 70 + 24 * k
    fig.line(190, y - 5, 222, y - 5, col, 2, dash)
    fig.text(230, y, lab, 13, col, "start")

E = lambda e: 50 - (e + 0.92) / 0.27 * 240
fig.text(510, 22, "Energy of H_2 at 1.4 bohr", weight="bold")
fig.line(410, E(-0.92), 410, E(-1.19))
for e in (-0.95, -1.0, -1.05, -1.1, -1.15):
    fig.line(405, E(e), 410, E(e))
    fig.text(401, E(e) + 5, f"{e:.2f}".replace("-", "−"), 13, anchor="end")
for name, e in (("STO-1G", -0.9753), ("STO-3G", -1.1167), ("6-31G", -1.1267), ("31 s functions", -1.1335)):
    k = {"STO-1G": 0, "STO-3G": 1, "6-31G": 2, "31 s functions": 3}[name]
    x = 422 + 52 * k
    fig.line(x, E(e), x + 40, E(e), RED, 3)
    ty = {0: 22, 1: -12, 2: -34, 3: -56}[k]
    fig.text(x + 20, E(e) + ty, name, 13)
    if k > 1:
        fig.line(x + 20, E(e) - 5, x + 20, E(e) + ty + 6, INK, 0.8)
fig.line(410, E(-1.1746), 630, E(-1.1746), GREEN, 2, "8 4")
fig.text(630, E(-1.1746) + 19, "measured", 13, GREEN, "end")
fig.text(415, 320, "vertical axis: total energy in hartree", 13, anchor="start")
fig.save(__file__)
