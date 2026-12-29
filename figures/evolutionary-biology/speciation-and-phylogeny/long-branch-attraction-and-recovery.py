"""Left: true four-taxon tree with two long branches, and the wrong tree that parsimony prefers.
Right: share of simulated alignments (Jukes-Cantor, 300 per length) from which three methods recover the
true grouping AB|CD: parsimony, raw distances and corrected distances (smallest sum of two distances).
Used by content/evolutionary-biology/speciation-and-phylogeny/phylogenetic-inference.md
"""
import random
from collections import Counter
from itertools import accumulate, product
from math import exp, log, log10
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

random.seed(4)
LONG, SHORT, INNER, REPS = 0.8, 0.05, 0.05, 300


def P(d):
    same, diff = 0.25 + 0.75 * exp(-4 * d / 3), 0.25 - 0.25 * exp(-4 * d / 3)
    return [[same if i == j else diff for j in range(4)] for i in range(4)]


L, S, I = P(LONG), P(SHORT), P(INNER)
patterns = list(product(range(4), repeat=4))  # states at A, B, C, D
prob = [sum(0.25 * L[x][a] * S[x][b] * I[x][y] * L[y][c] * S[y][d] for x in range(4) for y in range(4))
        for a, b, c, d in patterns]
cum = list(accumulate(prob))
SPLITS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]


def share_first(scores):
    """1 if the first score is the only smallest one, 1/k if k are tied, otherwise 0."""
    m = min(scores)
    ties = sum(s <= m + 1e-12 for s in scores)
    return 1 / ties if scores[0] <= m + 1e-12 else 0


def recovery(n):
    out = [0, 0, 0]
    for _ in range(REPS):
        c = Counter(random.choices(patterns, cum_weights=cum, k=n))
        pars = [-sum(v for s, v in c.items() if s[i] == s[j] != s[k] == s[m]) for (i, j), (k, m) in SPLITS]
        p = {(i, j): sum(v for s, v in c.items() if s[i] != s[j]) / n for i in range(4) for j in range(i + 1, 4)}
        d = {q: -0.75 * log(1 - 4 * min(v, 0.745) / 3) for q, v in p.items()}
        out = [o + share_first(s) for o, s in
               zip(out, (pars, [p[a] + p[b] for a, b in SPLITS], [d[a] + d[b] for a, b in SPLITS]))]
    return [o / REPS for o in out]


fig = Svg(660, 370)
fig.text(130, 24, "True tree", 14, weight="bold")
fig.line(100, 95, 160, 95, INK, 2.2)
for x, y, x2, y2, name, tx, ty in ((100, 95, 30, 45, "A", 20, 45), (100, 95, 88, 120, "B", 84, 137),
                                   (160, 95, 230, 45, "C", 240, 45), (160, 95, 172, 120, "D", 176, 137)):
    fig.line(x, y, x2, y2, INK, 2.2)
    fig.text(tx, ty, name, 15, weight="bold")
fig.text(78, 55, "0.8", 13)
fig.text(182, 55, "0.8", 13)
fig.text(130, 87, "0.05", 13)
fig.text(70, 116, "0.05", 13)
fig.text(191, 116, "0.05", 13)
fig.text(130, 192, "Tree chosen by parsimony", 14, weight="bold")
fig.line(110, 265, 150, 265, RED, 2.2, "6 4")
for x, y, x2, y2, name, tx, ty in ((110, 265, 60, 222, "A", 48, 226), (110, 265, 60, 308, "C", 48, 318),
                                   (150, 265, 172, 246, "B", 183, 248), (150, 265, 172, 284, "D", 183, 294)):
    fig.line(x, y, x2, y2, RED, 2.2)
    fig.text(tx, ty, name, 15, weight="bold")
fig.text(130, 345, "long branches wrongly joined", 13)

sizes = (100, 200, 500, 1000, 2000, 5000, 10000)
data = [recovery(n) for n in sizes]
print(*zip(sizes, data), sep="\n")
X, Y = (lambda n: 325 + 150 * (log10(n) - 2)), (lambda v: 295 - 240 * v)
fig.text(475, 24, "True grouping recovered", 14, weight="bold")
fig.line(325, 295, 635, 295, INK, 1.2)
fig.line(325, 295, 325, 45, INK, 1.2)
for n in (100, 1000, 10000):
    fig.line(X(n), 295, X(n), 300, INK, 1.2)
    fig.text(X(n), 316, str(n), 13)
for v in (0, 0.5, 1):
    fig.line(320, Y(v), 325, Y(v), INK, 1.2)
    fig.text(316, Y(v) + 5, f"{v:g}", 13, anchor="end")
for k, col, dash in ((0, RED, "6 4"), (1, OCHRE, "2 4"), (2, BLUE, None)):
    fig.path([(X(n), Y(r[k])) for n, r in zip(sizes, data)], col, 2.4, dash)
    for n, r in zip(sizes, data):
        x, y = X(n), Y(r[k])
        if k == 0:
            fig.circle(x, y, 4, fill=col, stroke=col)
        elif k == 1:
            fig.rect(x - 4, y - 4, 8, 8, fill="#ffffff", stroke=col, width=2)
        else:
            fig.circle(x, y, 4, fill="#ffffff", stroke=col, width=2)
fig.text(430, 85, "corrected distances", 13, BLUE)
fig.text(400, 210, "parsimony (dots)", 13, RED, "start")
fig.text(400, 228, "raw distances (squares)", 13, OCHRE, "start")
fig.text(475, 345, "sites in the alignment", 13)
fig.save(__file__)
