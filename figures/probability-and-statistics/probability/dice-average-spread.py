"""Exact distributions of the average of 1, 4 and 16 fair dice, with mean and standard
deviation. Used by probability-and-statistics/probability/expectation-and-variance."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, PALE

d = Diagram(660, 420)
X, W = 130, 490
px = lambda v: X + (v - 0.5) / 6 * W
for row, n in enumerate((1, 4, 16)):
    Y = 105 + 125 * row
    pmf = {0: 1.0}
    for _ in range(n):
        new = {}
        for s, p in pmf.items():
            for f in range(1, 7):
                new[s + f] = new.get(s + f, 0) + p / 6
        pmf = new
    top = max(pmf.values())
    w = W / 6 / n * 0.8
    for s, p in pmf.items():
        h = p / top * 80
        if h >= 0.3:
            d.box(px(s / n) - w / 2, Y - h, w, h, fill=PALE["blue"], lw=0.8)
    d.line([(X, Y), (X + W, Y)])
    sd = math.sqrt(sum(p * (s / n - 3.5) ** 2 for s, p in pmf.items()))
    a, b, yb = px(3.5 - sd), px(3.5 + sd), Y + 12
    d.line([(a, yb), (b, yb)], color=RED, lw=3)
    for x in (a, b, px(3.5)):
        d.line([(x, yb - 5), (x, yb + 5)], color=RED, lw=2)
    d.text(X - 12, Y - 48, f"{n} {'die' if n == 1 else 'dice'}", anchor="end", bold=True)
    d.text(X - 12, Y - 26, f"σ = {sd:.3f}", anchor="end", size=13)
for v in range(1, 7):
    d.text(px(v), 383, v, size=13)
d.text(px(3.5), 405, "average of the dice", size=13)
d.save(__file__)
