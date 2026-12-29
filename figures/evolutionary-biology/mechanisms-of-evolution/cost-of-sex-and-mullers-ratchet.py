"""Left: frequency of asexual females from 1 in 10,000 when the cost of sex c is 2, 1.5 or 1.1,
q' = c q / (1 + (c - 1) q).
Right: simulated mean number of harmful mutations per haploid genome, N = 500, U = 0.1 new
mutations per genome and generation, s = 0.02, multiplicative fitness, unlinked loci, seed fixed.
Asexual: copy of one parent. Sexual: each mutation of either parent is inherited with probability 1/2.

Used by content/evolutionary-biology/mechanisms-of-evolution/evolution-of-sex.md
"""
import random
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

T, B = 60, 310
fig = Svg(660, 375, font=14)


def axes(L, R, xmax, xticks, ymax, yticks, title, xlabel, ylabel):
    X = lambda x: L + x / xmax * (R - L)
    Y = lambda y: B - y / ymax * (B - T)
    fig.text((L + R) / 2, 22, title, weight="bold")
    fig.text(L - 32, 46, ylabel, 13, anchor="start")
    fig.line(L, B, R, B)
    fig.line(L, B, L, T)
    for v in yticks:
        fig.line(L - 5, Y(v), L, Y(v))
        fig.text(L - 9, Y(v) + 5, f"{v:g}", 13, anchor="end")
    for t in xticks:
        fig.line(X(t), B, X(t), B + 5)
        fig.text(X(t), B + 20, str(t), 13)
    fig.text((L + R) / 2, 350, xlabel)
    return X, Y


X, Y = axes(50, 315, 60, (0, 20, 40, 60), 1, (0, 0.5, 1), "Spread of asexual females", "generations", "frequency of asexuals")
for c, col, dash in ((2, RED, None), (1.5, INK, "8 4"), (1.1, BLUE, "2 4")):
    q, pts = 1e-4, []
    for t in range(61):
        pts.append((X(t), Y(q)))
        q = c * q / (1 + (c - 1) * q)
    fig.path(pts, col, 2.4, dash)
fig.text(X(11), Y(0.62), "c = 2", 13, RED, "end")
fig.text(X(27.5), Y(0.62), "c = 1.5", 13, INK, "start")
fig.text(X(58), Y(0.07), "c = 1.1", 13, BLUE, "end")

rnd = random.Random(3)
N, U, S, G = 500, 0.1, 0.02, 1000


def poisson():
    k, x, lim = 0, rnd.random(), exp(-U)
    while x > lim:
        k, x = k + 1, x * rnd.random()
    return k


def run(sexual):
    pop, new, out = [frozenset()] * N, 0, []
    for g in range(G + 1):
        if g % 20 == 0:
            loads = [len(i) for i in pop]
            out.append((g, sum(loads) / N, min(loads)))
        w = [(1 - S) ** len(i) for i in pop]
        mum = rnd.choices(pop, w, k=N)
        dad = rnd.choices(pop, w, k=N) if sexual else mum
        nxt = []
        for a, b in zip(mum, dad):
            child = set(a & b) | {m for m in sorted(a ^ b) if rnd.random() < 0.5} if sexual else set(a)
            for _ in range(poisson()):
                new += 1
                child.add(new)
            nxt.append(frozenset(child))
        pop = nxt
    return out


X, Y = axes(385, 635, G, (0, 500, 1000), 20, (0, 5, 10, 15, 20), "Muller's ratchet, simulated", "generations", "harmful mutations per genome")
A, SX = run(False), run(True)
print("asexual end", A[-1], "sexual end", SX[-1], [r for r in A if r[0] % 200 == 0], [r for r in SX if r[0] % 200 == 0])
print("sexual mean after 300", sum(r[1] for r in SX if r[0] >= 300) / sum(r[0] >= 300 for r in SX))
fig.path([(X(g), Y(m)) for g, m, _ in A], RED, 2.4)
fig.path([(X(g), Y(m)) for g, _, m in A], RED, 1.6, "2 4")
fig.path([(X(g), Y(m)) for g, m, _ in SX], BLUE, 2.4, "8 4")
fig.text(X(560), Y(14.6), "asexual, mean", 13, RED, "end")
fig.text(X(690), Y(8.2), "fewest", 13, RED, "start")
fig.text(X(990), Y(2.6), "sexual, mean", 13, BLUE, "end")
fig.save(__file__)
