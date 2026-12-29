"""Left: decay of D/D0 for recombination fractions 0.5, 0.05, 0.01 and 0.001.
Right: heterozygosity left after a selective sweep, relative to its value before,
at distance c from the favoured allele: phi (2 - phi), phi = 1 - p0^(c/s), p0 = 1e-4.
Distances use 1 centimorgan per million base pairs.

Used by content/evolutionary-biology/population-genetics/linkage-disequilibrium.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

T, B = 60, 310
Y = lambda v: B - v * (B - T)
fig = Svg(660, 375, font=14)


def panel(L, R, lo, hi, ticks, title, xlabel, ylabel):
    X = lambda x: L + (x - lo) / (hi - lo) * (R - L)
    fig.text((L + R) / 2, 22, title, weight="bold")
    fig.text(L - 32, 46, ylabel, 13, anchor="start")
    fig.line(L, B, R, B)
    fig.line(L, B, L, T)
    for v in (0, 0.5, 1):
        fig.line(L - 5, Y(v), L, Y(v))
        fig.text(L - 9, Y(v) + 5, f"{v:g}", 13, anchor="end")
    for t in ticks:
        fig.line(X(t), B, X(t), B + 5)
        fig.text(X(t), B + 20, f"{t:g}".replace("-", "\u2212"), 13)
    fig.text((L + R) / 2, 350, xlabel)
    return X


X = panel(50, 310, 0, 100, (0, 25, 50, 75, 100), "Decay of the association", "generations", "D / D_0")
for c, col, dash in ((0.001, INK, None), (0.01, BLUE, "9 4"), (0.05, GREEN, "5 3"), (0.5, RED, "2 4")):
    ts = [i / 4 for i in range(41)] + list(range(11, 101, 2)) + [100]
    fig.path([(X(t), Y((1 - c) ** t)) for t in ts if c < 0.5 or t <= 12], col, 2.4, dash)
fig.text(X(98), Y(0.96), "c = 0.001", 13, INK, "end")
fig.text(X(98), Y(0.53), "c = 0.01", 13, BLUE, "end")
fig.text(X(30), Y(0.27), "c = 0.05", 13, GREEN, "start")
fig.text(X(8), Y(0.05), "c = 0.5", 13, RED, "start")

X = panel(390, 645, -2, 2, (-2, -1, 0, 1, 2), "Variation after a sweep", "distance (million base pairs)", "heterozygosity (after / before)")
P0 = 1e-4
for s, col, dash in ((0.05, RED, None), (0.01, BLUE, "8 4")):
    pts = []
    for i in range(-50, 51):
        x = 2 * (i / 50) * abs(i / 50)
        phi = 1 - P0 ** (abs(x) * 0.01 / s)
        pts.append((X(x), Y(phi * (2 - phi))))
    fig.path(pts, col, 2.4, dash)
fig.text(X(0.32), Y(0.55), "s = 0.05", 13, RED, "start")
fig.text(X(-0.85), Y(0.55), "s = 0.01", 13, BLUE, "end")
fig.line(X(-0.80), Y(0.565), X(-0.07), Y(0.565), BLUE, 1)
fig.save(__file__)
