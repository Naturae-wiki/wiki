"""Titration curves at 25 °C: 20.0 mL of 0.150 mol/L HCl or ethanoic acid (Ka = 1.8e-5) with 0.100 mol/L
NaOH, from the full charge balance, with the transition ranges of two indicators.
Used by general-chemistry/equilibrium-acids-and-bases/acid-base-titrations."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

KW, KA, CA, VA, CB = 1e-14, 1.8e-5, 0.150, 20.0, 0.100


def volume(pH, K=None):
    """Volume of base (mL) at a given pH; K=None is a strong acid."""
    h = 10 ** -pH
    a = K / (K + h) if K else 1.0
    d = h - KW / h
    return VA * (CA * a - d) / (CB + d)


def curve(K, vmax=45.0):
    lo, hi = 0.0, 13.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if volume(mid, K) < 0 else (lo, mid)
    start, (lo, hi) = hi, (7.0, 13.0)
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if volume(mid, K) < vmax else (lo, mid)
    return [(volume(p, K), p) for p in [start + (hi - start) * i / 90 for i in range(91)]]


fig = Svg(660, 440)
X = lambda v: 70 + v * 12.4
Y = lambda p: 380 - p * 24.5
for lo, hi, col, name, how in ((3.1, 4.4, "#f0d9c9", "methyl orange", "red to yellow, 3.1–4.4"),
                               (8.3, 10.0, "#ecd3dc", "phenolphthalein", "colourless to pink, 8.3–10.0")):
    fig.rect(X(0), Y(hi), X(45) - X(0), Y(lo) - Y(hi), col, "none")
    x = X(31.2) if lo < 5 else X(0.6)
    fig.text(x, (Y(lo) + Y(hi)) / 2 - 2, name, 13, anchor="start", weight="bold")
    fig.text(x, (Y(lo) + Y(hi)) / 2 + 13, how, 13, anchor="start")
for p in range(0, 14, 2):
    fig.line(X(0) - 5, Y(p), X(0), Y(p), INK, 1.2)
    fig.text(X(0) - 10, Y(p) + 5, str(p), 13, anchor="end")
for v in range(0, 50, 5):
    fig.line(X(v), Y(0), X(v), Y(0) + 5, INK, 1.2)
    fig.text(X(v), Y(0) + 21, str(v), 13)
fig.line(X(0), Y(0), X(45.5), Y(0))
fig.line(X(0), Y(0), X(0), Y(13.5))
fig.text(X(22.5), 426, "volume of 0.100 mol/L NaOH added / mL", 14)
fig.text(X(0) - 25, 24, "pH", 14)
fig.line(X(30), Y(0), X(30), Y(13.2), INK, 1.1, "2 4")
fig.text(X(29.4), Y(12.6), "equivalence, 30.0 mL", 13, anchor="end")
fig.path([(X(v), Y(p)) for v, p in curve(None)], BLUE, 2.4, "8 4")
fig.path([(X(v), Y(p)) for v, p in curve(KA)], RED, 2.6)
fig.circle(X(15), Y(4.745), 4.5, RED, RED)
fig.text(X(16), Y(4.745) - 20, "half-equivalence: pH = pK_a = 4.74", 13, RED, "end")
fig.circle(X(30), Y(8.76), 4.5, RED, RED)
fig.text(X(31), Y(8.76) + 5, "8.76", 13, RED, "start")
fig.circle(X(30), Y(7), 4.5, BLUE, BLUE)
fig.text(X(31), Y(7) + 5, "7.00", 13, BLUE, "start")
fig.text(X(1.2), Y(2.35), "ethanoic acid", 14, RED, "start")
fig.text(X(12), Y(0.45), "hydrochloric acid", 14, BLUE, "start")
fig.save(__file__)
