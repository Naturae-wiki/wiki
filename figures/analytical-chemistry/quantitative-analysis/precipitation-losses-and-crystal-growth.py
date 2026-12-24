"""Left: sulfate left in solution against the excess of barium ions, from the solubility product.
Right: rates of nucleation (classical exponential law, illustrative barrier) and of growth against
the supersaturation. Used by content/analytical-chemistry/quantitative-analysis/gravimetric-analysis.md
"""
import sys
from math import exp, log, log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

K, T = 1.1e-10, 2.2006e-3 / 0.250   # Ksp of BaSO4; total sulfate, mol/L


def lost(e):                         # e: relative excess of barium; percent of sulfate in solution
    d = e * T
    return 100 * (-d + sqrt(d * d + 4 * K)) / 2 / T


fig = Svg(660, 330)
# left
X = lambda e: 70 + 25 * (100 * e + 1)
Y = lambda p: 62 + 52 * (0.5 - log10(p))
fig.line(70, Y(10 ** -3.5), 350, Y(10 ** -3.5))
fig.line(70, Y(10 ** -3.5), 70, 52)
for k, s in ((0, "1%"), (-1, "0.1%"), (-2, "0.01%"), (-3, "0.001%")):
    fig.line(65, Y(10 ** k), 70, Y(10 ** k))
    fig.text(62, Y(10 ** k) + 4.5, s, 13, anchor="end")
for e in (0, 2, 4, 6, 8, 10):
    fig.line(X(e / 100), 270, X(e / 100), 275)
    fig.text(X(e / 100), 291, f"{e}", 13)
fig.text(210, 314, "excess of barium ions / %", 13)
fig.text(205, 26, "Sulfate left in solution", 15, weight="bold")
es = [-0.01 + 0.02 * i / 60 for i in range(61)] + [0.01 + 0.09 * i / 30 for i in range(1, 31)]
fig.path([(X(e), Y(lost(e))) for e in es], BLUE, 2.4)
fig.circle(X(0), Y(lost(0)), 4.5, fill=RED, stroke=RED)
fig.text(X(0) + 12, Y(lost(0)) - 6, "equal amounts: 0.12%", 13, RED, "start")
fig.circle(X(0.1), Y(lost(0.1)), 4.5, fill=RED, stroke=RED)
fig.text(X(0.1), Y(lost(0.1)) - 14, "0.0014%", 13, RED)

# right
X = lambda s: 415 + 11.5 * (s - 1)
Y = lambda r: 270 - 110 * r
B, SX = 20.0, 15.0
nuc = lambda s: exp(-B * (1 / log(s) ** 2 - 1 / log(SX) ** 2))
fig.line(415, 270, 645, 270)
fig.line(415, 270, 415, 52)
fig.text(530, 26, "Nucleation against growth", 15, weight="bold")
for s in (1, 5, 10, 15, 20):
    fig.line(X(s), 270, X(s), 275)
    fig.text(X(s), 291, str(s), 13)
fig.text(530, 314, "supersaturation ratio", 13)
fig.text(402, 160, "relative rate", 13)
fig.parts[-1] = fig.parts[-1].replace("<text ", '<text transform="rotate(-90 402 160)" ')
fig.path([(X(1), Y(0)), (X(20.5), Y(19.5 / 14))], OCHRE, 2.4, "7 4")
fig.path([(X(s), Y(nuc(s))) for s in [1.5 + 19 * i / 70 for i in range(71)]], BLUE, 2.4)
fig.text(X(9.3), Y(0.80), "growth", 14, OCHRE, "end")
fig.text(X(12.6), Y(0.32), "nucleation", 14, BLUE, "start")
fig.text(X(3), Y(1.6), "few, large crystals", 13, INK, "start")
fig.arrow(X(4.5), Y(1.55), X(4.5), Y(0.38), INK, 1.2)
fig.save(__file__)
