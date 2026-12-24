"""Exact probabilities of the throw on which the first and the third six of a fair die appear.
Used by probability-and-statistics/probability/geometric-and-negative-binomial-distributions."""
import sys
from math import comb
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, PALE

p, M = 1 / 6, 40
d = Diagram(680, 430)
X, W = 60, 590
for Y, r, top, ticks, title in ((170, 1, 0.18, (0, 0.05, 0.1, 0.15), "first six (geometric)"),
                                (370, 3, 0.06, (0, 0.02, 0.04, 0.06), "third six (negative binomial, r = 3)")):
    H = 140
    d.axes(X, Y, W, H, [((n - .5) / M, n) for n in (1, 5, 10, 15, 20, 25, 30, 35, 40)],
           [(t / top, f"{t:.2f}") for t in ticks], "number of throws")
    for n in range(r, M + 1):
        h = comb(n - 1, r - 1) * p**r * (1 - p)**(n - r) / top * H
        d.box(X + (n - 1) * W / M + 2, Y - h, W / M - 4, h, fill=PALE["blue"], lw=1)
    xm = X + (r / p - .5) / M * W
    d.line([(xm, Y), (xm, Y - H + 8)], color=RED, dash="5 4", lw=2)
    d.text(xm + 7, Y - H + 14, f"mean {r / p:.0f}", color=RED, anchor="start", size=13)
    d.text(X + W, Y - H + 14, title, anchor="end", bold=True)
d.save(__file__)
