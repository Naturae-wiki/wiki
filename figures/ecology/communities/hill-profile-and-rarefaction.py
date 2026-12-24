"""Two model communities of 100 individuals: effective number of species against the order q,
and expected richness in a random subsample (rarefaction).

Used by content/ecology/communities/species-diversity.md
"""
import sys
from math import comb, exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

A, B = [50, 25, 12, 6, 4, 2, 1], [20] * 5


def hill(n, q):
    p = [x / sum(n) for x in n]
    if abs(q - 1) < 1e-9:
        return exp(-sum(x * log(x) for x in p))
    return sum(x**q for x in p) ** (1 / (1 - q))


def rarefied(n, m):
    total = sum(n)
    return sum(1 - comb(total - x, m) / comb(total, m) for x in n)


fig = Svg(660, 330, font=13)
Y0, H = 270, 210                       # baseline and height for 8 species


def y(s):
    return Y0 - s * H / 8


def panel(x0, w, title, xlabel, ticks, xmax):
    fig.text(x0 + w / 2, 26, title, 14, weight="bold")
    for s in range(0, 9, 2):
        fig.line(x0, y(s), x0 + w, y(s), "#d9d2c5", 1)
        fig.text(x0 - 8, y(s) + 4.5, str(s), anchor="end")
    fig.line(x0, Y0, x0 + w, Y0)
    fig.line(x0, Y0, x0, y(8))
    for t in ticks:
        X = x0 + w * t / xmax
        fig.line(X, Y0, X, Y0 + 5)
        fig.text(X, Y0 + 20, str(t))
    fig.text(x0 + w / 2, Y0 + 42, xlabel)


W, X1, X2 = 255, 45, 375
panel(X1, W, "Effective number of species", "order q", range(5), 4)
panel(X2, W, "Expected species in a subsample", "individuals in the subsample", range(0, 101, 20), 100)
for n, col, dash in ((A, RED, None), (B, BLUE, "7 4")):
    fig.path([(X1 + W * q / 4, y(hill(n, q))) for q in [i / 20 for i in range(81)]], col, 2.2, dash)
    fig.path([(X2 + W * m / 100, y(rarefied(n, m))) for m in [1, 2, 3, 4, 5, 6, 8, 10] + list(range(12, 101, 2))],
             col, 2.2, dash)
for q in (0, 1, 2):
    fig.circle(X1 + W * q / 4, y(hill(A, q)), 4, fill=RED, stroke=RED)
    fig.text(X1 + W * q / 4 + 9, y(hill(A, q)) - 5, f"{hill(A, q):.2f}".replace("7.00", "7"), color=RED, anchor="start")
fig.text(X1 + W - 4, y(5) - 8, "B, even", color=BLUE, anchor="end")
fig.text(X1 + W - 4, y(hill(A, 4)) - 14, "A, uneven", color=RED, anchor="end")
fig.text(X2 + W - 4, y(5) + 19, "B, even", color=BLUE, anchor="end")
fig.text(X2 + W * 0.62, y(6.5) - 10, "A, uneven", color=RED, anchor="end")
fig.save(__file__)
