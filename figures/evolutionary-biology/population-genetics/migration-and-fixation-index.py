"""Left: four demes converge on the common mean 0.5 with migration m = 0.05 (no drift).
Right: equilibrium F_ST = 1/(1 + 4Nm) of the island model against Nm.

Used by content/evolutionary-biology/population-genetics/gene-flow-and-population-structure.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

T, B = 60, 320
Y = lambda p: B - p * (B - T)
fig = Svg(660, 380, font=14)


def panel(L, R, xmax, ticks, title, xlab, ylab):
    X = lambda t: L + t / xmax * (R - L)
    fig.text((L + R) / 2, 24, title, weight="bold")
    fig.line(L, B, R, B)
    fig.line(L, B, L, T)
    for v in (0, 0.5, 1):
        fig.line(L - 5, Y(v), L, Y(v))
        fig.text(L - 9, Y(v) + 5, f"{v:g}", 13, anchor="end")
    for t in ticks:
        fig.line(X(t), B, X(t), B + 5)
        fig.text(X(t), B + 20, str(t), 13)
    fig.text((L + R) / 2, 362, xlab)
    fig.text(L - 30, 46, ylab, 13, anchor="start")
    return X


X = panel(50, 310, 80, (0, 20, 40, 60, 80), "Migration alone, m = 0.05", "generations", "allele frequency")
for p0, c, d in ((0.9, RED, None), (0.7, OCHRE, "8 4"), (0.3, GREEN, "2 4"), (0.1, BLUE, "10 3 2 3")):
    fig.path([(X(t), Y(0.5 + (p0 - 0.5) * 0.95 ** t)) for t in range(81)], c, 2.4, d)
fig.text(X(48), Y(0.66), "common mean 0.5", 13)
X = panel(390, 640, 5, range(6), "Migration and drift", "migrants per generation, Nm", "F_{ST} at equilibrium")
xs = [5 * (i / 80) ** 2 for i in range(81)]
fig.path([(X(x), Y(1 / (1 + 4 * x))) for x in xs], BLUE, 2.6)
for x, s in ((0.25, "Nm = 0.25: 0.50"), (1, "Nm = 1: 0.20")):
    f = 1 / (1 + 4 * x)
    fig.circle(X(x), Y(f), 4.5, INK)
    fig.text(X(x) + 12, Y(f) - 8, s, 13, anchor="start")
fig.save(__file__)
