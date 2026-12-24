"""One simulated Poisson process (6 per hour, 3 hours) split at random into two.
Used by probability-and-statistics/stochastic-processes/poisson-process."""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY

rng = random.Random(8)
times, t = [], 0
while (t := t + rng.expovariate(6)) < 3:
    times.append((t, rng.random() < 1 / 3))
n1 = sum(k for _, k in times)
d = Diagram(700, 300)
x0, w = 170, 500
X = lambda t: x0 + w * t / 3
rows = [(60, f"all, rate 6 per h\n{len(times)} events"), (140, f"urgent, rate 2 per h\n{n1} events"),
        (220, f"other, rate 4 per h\n{len(times) - n1} events")]
for y, s in rows:
    d.line([(x0, y), (x0 + w, y)])
    for i, r in enumerate(s.split("\n")):
        d.text(x0 - 14, y - 9 + 18 * i, r, anchor="end", size=13)
for t, k in times:
    y = 140 if k else 220
    d.line([(X(t), 60), (X(t), y)], color=RED if k else GREY, lw=1, dash="3 4")
    d.node(X(t), 60, r=5, fill=INK)
    if k:
        d.box(X(t) - 5, y - 5, 10, 10, fill=RED, stroke=RED)
    else:
        d.node(X(t), y, r=5, fill=BLUE, stroke=BLUE)
for h in range(4):
    d.line([(X(h), 250), (X(h), 256)])
    d.text(X(h), 268, h, size=12)
d.line([(x0, 250), (x0 + w, 250)], color=INK, lw=1)
d.text(x0 + w / 2, 286, "time in hours", size=13)
d.save(__file__)
