"""Genotype frequencies p^2, 2pq, q^2 against p, with the worked sample (230, 180, 90) as open symbols.

Used by content/evolutionary-biology/population-genetics/hardy-weinberg-equilibrium.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, PAPER

L, R, T, B = 70, 630, 40, 330
X = lambda p: L + p * (R - L)
Y = lambda f: B - f * (B - T)
fig = Svg(660, 390, font=14)
fig.line(L, B, R, B)
fig.line(L, B, L, T)
for k in range(6):
    v = k / 5
    fig.line(X(v), B, X(v), B + 5)
    fig.text(X(v), B + 21, f"{v:.1f}", 13)
    fig.line(L - 5, Y(v), L, Y(v))
    fig.text(L - 10, Y(v) + 5, f"{v:.1f}", 13, anchor="end")
fig.text(350, 376, "frequency p of allele A")
fig.text(L - 40, 22, "genotype frequency", anchor="start")
P = [i / 60 for i in range(61)]
for f, c, d in ((lambda p: p * p, BLUE, None), (lambda p: 2 * p * (1 - p), RED, "9 4"),
                (lambda p: (1 - p) ** 2, GREEN, "2 4")):
    fig.path([(X(p), Y(f(p))) for p in P], c, 2.4, d)
fig.text(X(0.9), Y(0.93), "AA: p^2", color=BLUE, anchor="end")
fig.text(X(0.40), Y(0.55), "Aa: 2pq", color=RED)
fig.text(X(0.1), Y(0.91), "aa: q^2", color=GREEN, anchor="start")
counts = (230, 180, 90)
n = sum(counts)
p = (2 * counts[0] + counts[1]) / (2 * n)
fig.line(X(p), B, X(p), Y(0.60), INK, 1, "3 4")
fig.text(X(p), Y(0.62), f"sample, p = {p:.2f}", 13)
x = X(p)
y = [Y(c / n) for c in counts]
fig.circle(x, y[0], 6, PAPER, BLUE, 2.4)
fig.rect(x - 5.5, y[1] - 5.5, 11, 11, PAPER, RED, 2.4)
fig.path([(x, y[2] - 7), (x + 7, y[2] + 5), (x - 7, y[2] + 5)], GREEN, 2.4, fill=PAPER, close=True)
fig.save(__file__)
