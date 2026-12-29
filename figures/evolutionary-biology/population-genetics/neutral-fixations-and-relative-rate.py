"""Left: neutral mutations that reach fixation in two simulated Wright-Fisher populations (25 and 100
diploids, 0.004 new mutations per gene copy per generation, independent sites, 2500 generations).
Right: rate of substitution relative to neutral, S/(1 - exp(-S)) with S = 4*N*s.
Used by content/evolutionary-biology/population-genetics/neutral-theory.md
"""
import random
from math import exp
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

random.seed(1968)
U, T = 0.004, 2500


def binomial(n, p):
    return sum(random.random() < p for _ in range(n))


def simulate(N):
    """Return (number of mutations, list of paths of those fixed by generation T)."""
    M, count, fixed = 2 * N, 0, []
    for t in range(T):
        for _ in range(binomial(M, U)):
            count += 1
            k, path = 1, [(t, 1 / M)]
            while 0 < k < M and path[-1][0] < T:
                k = binomial(M, k / M)
                path.append((path[-1][0] + 1, k / M))
            if k == M:
                fixed.append(path)
    return count, fixed


fig = Svg(660, 400)
for y0, N, col in ((165, 25, RED), (345, 100, BLUE)):
    n, paths = simulate(N)
    times = [p[-1][0] - p[0][0] for p in paths]
    print(N, n, len(paths), sum(times) / len(times), 2 * N * U * T, U * T)
    X, Y = (lambda t: 52 + 300 * t / T), (lambda p, y0=y0: y0 - 115 * p)
    fig.text(202, y0 - 127, f"N = {N}: {n} mutations, {len(paths)} fixed", 14, weight="bold")
    for p in paths:
        step = max(1, len(p) // 11)
        pts = p[::step] + [p[-1]]
        fig.path([(X(a), Y(b)) for a, b in pts], col, 1.5)
        fig.circle(X(p[-1][0]), Y(1), 3, fill=col, stroke=col)
    fig.line(52, y0, 352, y0, INK, 1.2)
    fig.line(52, y0, 52, y0 - 115, INK, 1.2)
    for v in (0, 1):
        fig.text(46, Y(v) + 5, str(v), 13, anchor="end")
    for t in (0, 1000, 2000):
        fig.line(X(t), y0, X(t), y0 + 5, INK, 1.2)
        fig.text(X(t), y0 + 19, str(t), 13)
fig.text(202, 385, "generation (vertical: frequency)", 13)

X, Y = (lambda s: 520 + 11.5 * s), (lambda w: 345 - 29.5 * w)
fig.text(520, 38, "Rate relative to neutral", 14, weight="bold")
fig.line(405, 345, 635, 345, INK, 1.2)
fig.line(405, 345, 405, 50, INK, 1.2)
for s in (-10, -5, 0, 5, 10):
    fig.line(X(s), 345, X(s), 350, INK, 1.2)
    fig.text(X(s), 364, str(s).replace("-", "\u2212"), 13)
for w in (0, 1, 5, 10):
    fig.line(400, Y(w), 405, Y(w), INK, 1.2)
    fig.text(396, Y(w) + 5, str(w), 13, anchor="end")
fig.line(405, Y(1), 635, Y(1), INK, 1.2, "5 4")
fig.path([(X(s), Y(s / (1 - exp(-s)) if s else 1)) for s in [-10 + i / 3 for i in range(61)]], GREEN, 2.6)
fig.circle(X(0), Y(1), 5, fill="#ffffff", stroke=GREEN, width=2)
fig.text(X(0) - 6, Y(1) - 13, "neutral", 13, anchor="end")
fig.text(462, 256, "harmful", 13, italic=True)
fig.text(548, 150, "favoured", 13, italic=True, anchor="end")
fig.text(520, 385, "S = 4Ns", 13)
fig.save(__file__)
