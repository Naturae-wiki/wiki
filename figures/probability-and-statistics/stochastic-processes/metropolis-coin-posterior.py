"""Metropolis traces and histogram for the density p^7 (1-p)^3.
Used by probability-and-statistics/stochastic-processes/markov-chain-monte-carlo."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

import random


def weight(p):
    return p**7 * (1 - p)**3 if 0 < p < 1 else 0.0


def metropolis(start, step, n, seed=1):
    rng = random.Random(seed)
    p, chain = start, []
    for _ in range(n):
        c = p + rng.uniform(-step, step)
        if rng.random() < weight(c) / weight(p):
            p = c
        chain.append(p)
    return chain


good, slow = metropolis(0.02, 0.3, 100_000), metropolis(0.02, 0.02, 200)
d = Diagram(760, 340)
half = [(0, "0"), (0.5, "0.5"), (1, "1")]
f = d.axes(50, 280, 320, 220, [(i / 4, str(50 * i)) for i in range(5)], half, "step", "value of p")
d.line([f(0, .02)] + [f((i + 1) / 200, v) for i, v in enumerate(slow)], color=RED, lw=1.8, dash="6 3")
d.line([f(0, .02)] + [f((i + 1) / 200, v) for i, v in enumerate(good[:200])], color=BLUE)
d.line([(170, 28), (200, 28)], color=BLUE)
d.text(206, 28, "maximum step 0.3", anchor="start", size=13)
d.line([(170, 47), (200, 47)], color=RED, lw=1.8, dash="6 3")
d.text(206, 47, "maximum step 0.02", anchor="start", size=13)
g = d.axes(440, 280, 290, 220, half, [(i / 4, str(i)) for i in range(1, 4)], "value of p", "probability density")
bins, kept = [0] * 25, good[1000:]
for v in kept:
    bins[int(v * 25)] += 1
for i, c in enumerate(bins):
    h = c * 25 / len(kept) / 4
    if c:
        x, y = g(i / 25, h)
        d.box(x, y, 290 / 25, 280 - y, fill=PALE["blue"], stroke=GREY, lw=.8)
# shapes are drawn over lines, so add the curve as a shape
pts = " L".join("%.1f %.1f" % g(i / 100, 1320 * weight(i / 100) / 4) for i in range(101))
d.shapes.append(f'<path d="M{pts}" fill="none" stroke="{INK}" stroke-width="2"/>')
d.save(__file__)
