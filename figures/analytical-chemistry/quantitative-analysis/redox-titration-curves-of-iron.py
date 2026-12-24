"""Calculated titration curves of iron(II) with cerium(IV) and with permanganate at pH 0, 25 °C,
from the Nernst equation, with the transition band of an indicator at 1.06 V.
Used by content/analytical-chemistry/quantitative-analysis/redox-titrations.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

S, E1 = 0.05916, 0.771
CE, MN = (1.61, 1), (1.507, 5)


def frac(E, e2, n):
    """equivalents of oxidant added per iron at the potential E"""
    return (1 + 10 ** (n * (E - e2) / S)) / (1 + 10 ** ((E1 - E) / S))


def potential(t, e2, n):
    lo, hi = 0.3, 1.9
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if frac(m, e2, n) < t else (lo, m)
    return lo


fig = Svg(660, 380)
X = lambda t: 75 + 235 * t
Y = lambda E: 320 - 250 * (E - 0.6)
fig.rect(X(0), Y(1.119), X(2) - X(0), Y(1.001) - Y(1.119), fill="#EBCDC6", stroke="none")
fig.line(X(0), Y(0.6), X(2.03), Y(0.6))
fig.line(X(0), Y(0.6), X(0), Y(1.72))
for E in (0.6, 0.8, 1.0, 1.2, 1.4, 1.6):
    fig.line(X(0) - 5, Y(E), X(0), Y(E))
    fig.text(X(0) - 9, Y(E) + 4.5, f"{E:.1f}", 13, anchor="end")
for t in (0, 0.5, 1, 1.5, 2):
    fig.line(X(t), Y(0.6), X(t), Y(0.6) + 5)
    fig.text(X(t), Y(0.6) + 21, f"{t:g}", 13)
fig.text(310, 367, "oxidising equivalents added per mole of iron(II)")
fig.text(18, 185, "electrode potential / V")
fig.parts[-1] = fig.parts[-1].replace("<text ", '<text transform="rotate(-90 18 185)" ')
ts = [0.002, 0.005, 0.01, 0.02, 0.04] + [0.07 + 0.9 * i / 22 for i in range(23)] + [0.985, 0.995, 0.999, 0.9999]
ts = ts + [1] + [2 - t for t in reversed(ts)]
for (e2, n), col, dash in ((MN, RED, "8 4"), (CE, BLUE, None)):
    fig.path([(X(t), Y(potential(t, e2, n))) for t in ts], col, 2.4, dash)
fig.circle(X(1), Y(1.1905), 4.5, fill=BLUE, stroke=BLUE)
fig.circle(X(1), Y(1.3843), 4.5, fill=RED, stroke=RED)
fig.text(X(1) + 12, Y(1.1905) - 1, "equivalence, 1.19 V", 13, BLUE, "start")
fig.text(X(1) - 12, Y(1.3843) + 4, "equivalence, 1.38 V", 13, RED, "end")
fig.text(X(1.5), Y(1.63), "cerium(IV)", 14, BLUE)
fig.text(X(1.5), Y(1.42), "permanganate, pH 0", 14, RED)
fig.text(X(0.05), Y(1.045), "indicator changes colour", 13, INK, "start")
fig.line(X(0.5), Y(0.6), X(0.5), Y(0.771), INK, 1.2, "3 3")
fig.text(X(0.5) + 10, Y(0.69), "half-way: 0.771 V, the iron couple", 13, INK, "start")
fig.save(__file__)
