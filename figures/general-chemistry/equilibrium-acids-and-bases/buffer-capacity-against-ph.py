"""Buffer capacity of ethanoic acid / ethanoate mixtures against pH at 25 °C, for total concentrations
0.10 and 0.20 mol/L, and of water with strong acid or base alone. Ka = 1.8e-5.
Used by general-chemistry/equilibrium-acids-and-bases/buffer-solutions."""
import sys
from math import log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

KA, KW = 1.8e-5, 1e-14
PK = -log10(KA)


def beta(pH, c):
    h = 10 ** -pH
    return log(10) * (h + KW / h + c * KA * h / (KA + h) ** 2)


fig = Svg(660, 400)
X = lambda p: 80 + (p - 2) * 54
Y = lambda b: 330 - b * 2000
fig.rect(X(PK - 1), Y(0.13), X(PK + 1) - X(PK - 1), Y(0) - Y(0.13), "#ece4d4", "none")
for k in range(0, 14, 2):
    fig.line(X(2), Y(k / 100), X(12), Y(k / 100), "#d9d2c5", 1)
    fig.text(X(2) - 8, Y(k / 100) + 5, f"{k / 100:.2f}", 13, anchor="end")
for p in range(2, 13):
    fig.line(X(p), Y(0), X(p), Y(0) + 5, INK, 1.2)
    fig.text(X(p), Y(0) + 21, str(p), 13)
fig.line(X(2), Y(0), X(12), Y(0))
fig.line(X(2), Y(0), X(2), Y(0.13))
fig.text(X(7), 382, "pH", 14)
fig.text(25, 24, "buffer capacity β / (mol/L per pH unit)", 14, anchor="start")
fig.text(X(PK), Y(0.13) - 8, "pK_a ± 1", 13)
fig.line(X(PK), Y(0), X(PK), Y(0.13), INK, 1.2, "2 4")
for c, col, dash, w in ((0.20, BLUE, None, 2.6), (0.10, RED, "9 4", 2.6), (0, INK, "2 3", 2)):
    fig.path([(X(2 + 10 * k / 90), Y(beta(2 + 10 * k / 90, c))) for k in range(91)], col, w, dash)
fig.text(X(6.0), Y(0.095), "ethanoic acid + ethanoate,", 14, BLUE, "start")
fig.text(X(6.0), Y(0.084), "0.20 mol/L in total", 14, BLUE, "start")
fig.text(X(6.0), Y(0.055), "0.10 mol/L in total", 14, RED, "start")
fig.line(X(5.93), Y(0.0575), X(5.16), Y(0.0525), RED, 1)
fig.line(X(5.93), Y(0.0975), X(5.23), Y(0.0925), BLUE, 1)
fig.text(X(11.0), Y(0.024), "strong acid or base only", 13, INK, "end")
fig.save(__file__)
