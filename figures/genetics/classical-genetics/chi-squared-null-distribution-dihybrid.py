"""Null distribution of the chi-squared statistic for a 9:3:3:1 cross with 320 offspring.

Bars: 20,000 simulated crosses that truly follow 9:3:3:1. Curve: chi-squared density with 3 degrees
of freedom. Marks: the 5% critical value and the two worked examples of the page.
Used by content/genetics/classical-genetics/chi-squared-test-of-genetic-ratios.md
"""
import random
import sys
from math import exp, pi, sqrt
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

N, RUNS, STEP, XMAX = 320, 20000, 0.5, 14
EXPECTED = [N * r / 16 for r in (9, 3, 3, 1)]
CRITICAL = 7.815


def statistic(counts):
    return sum((o - e) ** 2 / e for o, e in zip(counts, EXPECTED))


rng = random.Random(1866)
bins, beyond = [0] * int(XMAX / STEP), 0
for _ in range(RUNS):
    counts = [0] * 4
    for _ in range(N):
        u = rng.randrange(16)
        counts[(u >= 9) + (u >= 12) + (u >= 15)] += 1
    x = statistic(counts)
    beyond += x >= CRITICAL
    if x < XMAX:
        bins[int(x / STEP)] += 1
print("simulated fraction beyond the critical value:", beyond / RUNS)


def density(x):
    return sqrt(x) * exp(-x / 2) / sqrt(2 * pi)


X = lambda x: 70 + 560 * x / XMAX
Y = lambda y: 290 - 230 * y / 0.27

fig = Svg(660, 350, font=14)
for i, n in enumerate(bins):
    h = n / RUNS / STEP
    if h:
        fig.rect(X(i * STEP), Y(h), X(STEP) - X(0), 290 - Y(h), fill="#d9e2e8", stroke="#9fb3c0", width=0.8)
tail = [CRITICAL + (XMAX - CRITICAL) * i / 40 for i in range(41)]
fig.path([(X(CRITICAL), 290)] + [(X(x), Y(density(x))) for x in tail] + [(X(XMAX), 290)],
         RED, 1, fill="#d9a79c", close=True)
fig.path([(X(XMAX * i / 90), Y(density(XMAX * i / 90))) for i in range(91)], BLUE, 2.4)
fig.line(70, 290, 630, 290)
fig.line(70, 290, 70, 50)
for t in range(0, 15, 2):
    fig.line(X(t), 290, X(t), 295)
    fig.text(X(t), 311, str(t))
for t in (0, 0.1, 0.2):
    fig.line(65, Y(t), 70, Y(t))
    fig.text(60, Y(t) + 5, f"{t:g}", anchor="end")
fig.text(350, 338, "Value of the chi-squared statistic")
fig.text(70, 38, "Probability density", anchor="start")
fig.line(X(CRITICAL), 290, X(CRITICAL), 150, RED, 1.8, "6 4")
fig.text(X(CRITICAL), 125, "critical value 7.815", color=RED)
fig.text(X(CRITICAL), 143, "5% of true 9:3:3:1 crosses lie beyond", 13, RED)
for x, name, y in ((statistic([171, 68, 63, 18]), "cross 1", 72), (statistic([194, 47, 49, 30]), "cross 2", 215)):
    end = Y(density(x)) - 5 if x < 5 else 280
    fig.arrow(X(x) + (70 if x < 5 else 0), y, X(x) + (3 if x < 5 else 0), end - (4 if x < 5 else 0), INK, 1.6)
    if x < 5:
        fig.text(X(x) + 76, y + 5, f"{name}: {x:.2f}", anchor="start")
    else:
        fig.text(X(x), y - 8, f"{name}: {x:.2f}")
fig.text(X(4.0), Y(0.13), "3 degrees of freedom", color=BLUE, anchor="start")
fig.save(__file__)
