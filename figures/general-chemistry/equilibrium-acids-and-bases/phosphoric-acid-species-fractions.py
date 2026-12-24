"""Fractions of the four species of phosphoric acid against pH at 25 °C, computed from
Ka1 = 7.5e-3, Ka2 = 6.2e-8, Ka3 = 4.2e-13 (Chemistry 2e, Ka table).
Used by general-chemistry/equilibrium-acids-and-bases/polyprotic-acids."""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

KA = (7.5e-3, 6.2e-8, 4.2e-13)


def fractions(pH):
    h, t = 10 ** -pH, [1.0]
    for K in KA:
        t.append(t[-1] * K / h)
    return [x / sum(t) for x in t]


fig = Svg(660, 400)
X = lambda p: 70 + p * 40
Y = lambda a: 335 - a * 265
for a in (0, 0.25, 0.5, 0.75, 1):
    fig.line(X(0), Y(a), X(14), Y(a), "#d9d2c5", 1)
    fig.text(X(0) - 8, Y(a) + 5, f"{a:.2f}", 13, anchor="end")
for p in range(0, 15, 2):
    fig.line(X(p), Y(0), X(p), Y(0) + 5, INK, 1.2)
    fig.text(X(p), Y(0) + 21, str(p), 13)
fig.line(X(0), Y(0), X(14), Y(0))
fig.line(X(0), Y(0), X(0), Y(1))
fig.text(X(7), 386, "pH", 14)
fig.text(25, 24, "fraction of all phosphate", 14, anchor="start")
for i, K in enumerate(KA):
    p = -log10(K)
    fig.line(X(p), Y(0), X(p), Y(1) - 2, INK, 1.2, "2 4")
    fig.text(X(p), Y(1) - 10, f"pK_{{a{i + 1}}} = {p:.2f}", 13)
for i, (col, dash) in enumerate(((RED, None), (BLUE, "9 4"), (GREEN, None), (OCHRE, "9 4"))):
    pts = [(X(14 * k / 98), fractions(14 * k / 98)[i]) for k in range(99)]
    keep = [j for j, (_, a) in enumerate(pts) if a > 0.001]
    fig.path([(x, Y(a)) for x, a in pts[max(0, keep[0] - 1):keep[-1] + 2]], col, 2.5, dash)
fig.text(X(0.15), Y(0.60), "H_3PO_4", 15, RED, "start")
fig.text(X(4.67), Y(0.86), "H_2PO_4^{−}", 15, BLUE)
fig.text(X(9.79), Y(0.86), "HPO_4^{2−}", 15, GREEN)
fig.text(X(13.95), Y(0.60), "PO_4^{3−}", 15, OCHRE, "end")
fig.save(__file__)
