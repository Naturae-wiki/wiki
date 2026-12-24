"""Probability of the better of two actions under REINFORCE, eight runs with and eight without baseline.
Used by machine-learning/decisions-and-learning/policy-gradient-methods."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import math
import random

def run(b, seed, steps=200, lr=0.1):
    rng, th, out = random.Random(seed), 0.0, [0.5]
    for _ in range(steps):
        p = 1 / (1 + math.exp(-th))
        a = rng.random() < p
        r, score = (10, 1 - p) if a else (8, -p)
        th += lr * (r - b) * score
        out.append(1 / (1 + math.exp(-th)))
    return out

d = Diagram(680, 300)
for k, (b, name) in enumerate(((0, "no baseline"), (9, "baseline 9"))):
    at = d.axes(60 + 330 * k, 240, 260, 180, [(i / 4, str(50 * i)) for i in range(5)],
                [(0, "0"), (0.5, "0.5"), (1, "1")], "update", "probability of the better action")
    ends = []
    for seed in range(8):
        path = run(b, seed)
        ends.append(round(path[-1], 3))
        d.line([at(i / 200, p) for i, p in enumerate(path) if i % 2 == 0], color=RED if path[-1] < 0.5 else BLUE, lw=1.3,
               dash="5 3" if path[-1] < 0.5 else None)
    print(name, ends)
    d.text(60 + 330 * k + 130, 20, name, bold=True)
print(sum(run(0, s)[-1] < .5 for s in range(1000)), sum(run(9, s)[-1] < .5 for s in range(1000)))
d.save(__file__)
