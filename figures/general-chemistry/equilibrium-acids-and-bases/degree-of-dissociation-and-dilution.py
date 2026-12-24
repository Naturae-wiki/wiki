"""Degree of dissociation of three weak acids against total concentration (log scale) at 25 °C.
Solid: exact, from the charge balance including water. Dashed: the approximation sqrt(Ka/c).
Used by general-chemistry/equilibrium-acids-and-bases/weak-acids-and-bases."""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

KW = 1.0e-14


def alpha(K, c):
    """Bisection on log10[H3O+] in [H] = c K/(K + [H]) + Kw/[H]."""
    lo, hi = -8.0, 0.5
    for _ in range(60):
        mid = (lo + hi) / 2
        h = 10 ** mid
        lo, hi = (lo, mid) if h - c * K / (K + h) - KW / h > 0 else (mid, hi)
    return K / (K + 10 ** lo)


fig = Svg(660, 390)
X = lambda e: 80 + (e + 6) * 90          # e = log10 c, from -6 to 0
Y = lambda a: 325 - a * 280
for a in (0, 0.2, 0.4, 0.6, 0.8, 1):
    fig.line(X(-6), Y(a), X(0), Y(a), "#d9d2c5", 1)
    fig.text(X(-6) - 8, Y(a) + 5, f"{a:.1f}", 13, anchor="end")
for e in range(-6, 1):
    fig.line(X(e), Y(0), X(e), Y(0) + 5, INK, 1.2)
    fig.text(X(e), Y(0) + 22, f"10^{{{str(e).replace('-', '−')}}}" if e else "1", 13)
fig.line(X(-6), Y(0), X(0), Y(0))
fig.line(X(-6), Y(0), X(-6), Y(1))
fig.text(X(-3), 376, "total concentration c / (mol/L), log scale", 14)
fig.text(X(-6) - 45, 26, "degree of dissociation α", 14, anchor="start")
for K, col in ((1.8e-4, RED), (1.8e-5, BLUE), (2.9e-8, GREEN)):
    es = [-6 + 6 * i / 80 for i in range(81)]
    fig.path([(X(e), Y(alpha(K, 10 ** e))) for e in es], col, 2.6)
    ap = [(X(e), Y(sqrt(K / 10 ** e))) for e in [-6 + 6 * i / 160 for i in range(161)] if sqrt(K / 10 ** e) <= 1]
    fig.path(ap[::2], col, 1.6, "5 4")
fig.text(X(-3.0), Y(0.52), "methanoic acid, K_a = 1.8 × 10^{−4}", 14, RED, "start")
fig.text(X(-5.9), Y(0.52), "ethanoic acid,", 14, BLUE, "start")
fig.text(X(-5.9), Y(0.44), "K_a = 1.8 × 10^{−5}", 14, BLUE, "start")
fig.text(X(-5.9), Y(0.30), "hypochlorous acid,", 14, GREEN, "start")
fig.text(X(-5.9), Y(0.22), "K_a = 2.9 × 10^{−8}", 14, GREEN, "start")
fig.line(X(-2.05), Y(0.88), X(-1.65), Y(0.88), INK, 2.6)
fig.text(X(-1.55), Y(0.88) + 5, "exact", 13, anchor="start")
fig.line(X(-2.05), Y(0.79), X(-1.65), Y(0.79), INK, 1.6, "5 4")
fig.text(X(-1.55), Y(0.79) + 5, "√(K_a/c)", 13, anchor="start")
fig.save(__file__)
