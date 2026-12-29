"""Left: harmful copies added by mutation (u = 1e-5) and removed by selection (s = 1) per generation,
against the allele frequency q, for a recessive allele and for one with h = 0.02. Right: exact
equilibrium frequency and mutation load L/u against the dominance h.

Used by content/evolutionary-biology/population-genetics/mutation-selection-balance.md
"""
import sys
from math import log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

U, S = 1e-5, 1.0


def removed(q, h):
    """Fall of q in one generation of selection."""
    p = 1 - q
    w = 1 - 2 * h * S * p * q - S * q * q
    return p * q * S * (h * p + (1 - h) * q) / w


def qeq(h):
    a, b = S * (1 - 2 * h), h * S * (1 + U)
    return U / b if abs(a) < 1e-12 else (-b + sqrt(b * b + 4 * a * U)) / (2 * a)


def load(h):
    q = qeq(h)
    return (2 * h * S * q * (1 - q) + S * q * q) / U


fig = Svg(660, 380, font=14)
T, B = 60, 320
# left panel, log-log
L, R = 62, 330
X = lambda q: L + (log10(q) + 4) / 2 * (R - L)
Y = lambda v: B - (log10(v) + 7) / 4 * (B - T)
fig.text((L + R) / 2, 24, "Gain and loss per generation", weight="bold")
fig.line(L, B, R, B)
fig.line(L, B, L, T)
for e in (-4, -3, -2):
    fig.line(X(10 ** e), B, X(10 ** e), B + 5)
    fig.text(X(10 ** e), B + 21, f"10^{{−{-e}}}", 13)
for e in (-7, -6, -5, -4, -3):
    fig.line(L - 5, Y(10 ** e), L, Y(10 ** e))
    fig.text(L - 9, Y(10 ** e) + 5, f"10^{{−{-e}}}", 13, anchor="end")
fig.text((L + R) / 2, 364, "frequency q of the harmful allele")
fig.line(L, Y(U), R, Y(U), INK, 2)
fig.text(X(1.15e-4), Y(U) - 8, "mutation, u", 13, INK, "start")
qs = [10 ** (-4 + 2 * i / 60) for i in range(61)]
for h, c, d in ((0, RED, "7 4"), (0.02, BLUE, None)):
    pts = [(X(q), Y(removed(q, h))) for q in qs if 1e-7 <= removed(q, h) <= 1e-3]
    fig.path(pts, c, 2.4, d)
    fig.circle(X(qeq(h)), Y(U), 5, c, c)
    fig.line(X(qeq(h)), Y(U) + 7, X(qeq(h)), B, c, 1.2, "2 4")
fig.text(X(8e-4), Y(1.6e-4), "h = 0.02", 13, BLUE, "end")
fig.text(X(3.8e-3), Y(3.5e-6), "recessive", 13, RED, "start")
# right panel
L, R = 420, 600
X = lambda h: L + h / 0.1 * (R - L)
Y1 = lambda q: B - q / 3.5e-3 * (B - T)
Y2 = lambda v: B - v / 2.2 * (B - T)
fig.text((L + R) / 2, 24, "Equilibrium", weight="bold")
fig.line(L, B, R, B)
fig.line(L, B, L, T)
fig.line(R, B, R, T)
for h in (0, 0.05, 0.1):
    fig.line(X(h), B, X(h), B + 5)
    fig.text(X(h), B + 21, f"{h:g}", 13)
for q in (0, 0.001, 0.002, 0.003):
    fig.line(L - 5, Y1(q), L, Y1(q))
    fig.text(L - 9, Y1(q) + 5, f"{q:g}", 13, anchor="end")
for v in (0, 1, 2):
    fig.line(R, Y2(v), R + 5, Y2(v))
    fig.text(R + 9, Y2(v) + 5, str(v), 13, anchor="start")
hs = [0.1 * (i / 70) ** 2 for i in range(71)]
fig.path([(X(h), Y1(qeq(h))) for h in hs], RED, 2.4)
fig.path([(X(h), Y2(load(h))) for h in hs], BLUE, 2.4, "7 4")
fig.text((L + R) / 2, 364, "dominance h")
fig.text(L - 34, 47, "frequency q", 13, RED, "start")
fig.text(R + 34, 47, "load / u", 13, BLUE, "end")
fig.text(X(0.05), Y1(0.0006), "q", 14, RED)
fig.text(X(0.06), Y2(1.75), "load", 14, BLUE)
fig.save(__file__)
