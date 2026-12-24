"""When two separated populations pass a phylogenetic criterion, by kind of DNA read.

Probability that 10 gene copies sampled in each of two populations trace back, within each population,
to one ancestor living after the split (neutral genes, no gene flow, constant size N, coalescent model).
Mitochondrial DNA: a quarter of the nuclear effective size. Lower strips: the verdict at probability 1/2.
Used by content/evolutionary-biology/speciation-and-phylogeny/species-concepts.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN


def one_ancestor(n, t):
    """Probability that n copies have a single ancestor within t (unit: 2N generations)."""
    total = 0
    for k in range(1, n + 1):
        r = 1
        for i in range(k):
            r *= (n - i) / (n + i)
        total += (2 * k - 1) * (-1) ** (k - 1) * r * exp(-k * (k - 1) * t / 2)
    return max(0, total)


CURVES = [
    ("mitochondrial DNA", RED, None, lambda t: one_ancestor(10, 4 * t) ** 2),
    ("one nuclear gene", BLUE, "8 4", lambda t: one_ancestor(10, t) ** 2),
    ("20 nuclear genes, all", GREEN, "2 4", lambda t: one_ancestor(10, t) ** 40),
]


def half(f):
    a, b = 0, 20
    for _ in range(50):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < 0.5 else (a, m)
    return a


fig = Svg(660, 440, font=13)
X = lambda t: 175 + 50 * t
Y = lambda p: 262 - 215 * p
fig.text(20, 24, "Probability that both samples pass", anchor="start", weight="bold")
fig.line(X(0), Y(0), X(9), Y(0))
fig.line(X(0), Y(0), X(0), Y(1))
for p in (0, 0.5, 1):
    fig.line(X(0) - 5, Y(p), X(0), Y(p))
    fig.text(X(0) - 10, Y(p) + 4, f"{p:g}", anchor="end")
fig.line(X(0), Y(0.5), X(9), Y(0.5), width=0.8, dash="3 4")
for name, col, dash, f in CURVES:
    fig.path([(X(i * 0.1), Y(f(i * 0.1))) for i in range(91)], col, 2.4, dash)
fig.text(X(1.05), Y(1) - 8, "mitochondrial DNA", color=RED, anchor="start")
fig.text(X(2.5), Y(0.56), "one nuclear gene", color=BLUE, anchor="start")
fig.text(X(5.75), Y(0.62), "20 nuclear genes, all", color=GREEN, anchor="start")
for i, (name, col, dash, f) in enumerate(CURVES):
    y, x = 300 + 30 * i, X(half(f))
    fig.text(X(0) - 10, y + 15, name, color=col, anchor="end")
    fig.rect(X(0), y, x - X(0), 21, fill="#e9e2d3", width=1)
    fig.rect(x, y, X(9) - x, 21, fill="none", stroke=col, width=1.6)
    if x - X(0) > 70:
        fig.text((X(0) + x) / 2, y + 15, "one species")
    fig.text((x + X(9)) / 2, y + 15, "two species", color=col)
for t in range(0, 10):
    fig.line(X(t), 390, X(t), 395)
    fig.text(X(t), 410, str(t))
fig.line(X(0), 390, X(9), 390)
fig.text(X(4.5), 431, "time since the populations separated (units of 2N generations)")
fig.save(__file__)
