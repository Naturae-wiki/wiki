"""Exact sampling distribution of the mean of n draws with replacement from 2, 4, 6, 12,
for n = 1, 2, 8, by repeated convolution. Used by sampling-distributions."""
from collections import Counter
from math import sqrt
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

values = [2, 4, 6, 12]
d = Diagram(840, 300)
for k, n in enumerate((1, 2, 8)):
    dist = Counter({0: 1.0})
    for _ in range(n):
        new = Counter()
        for s, p in dist.items():
            for v in values:
                new[s + v] += p / 4
        dist = new
    x0 = 50 + k * 275
    at = d.axes(x0, 245, 220, 180, [(v / 14, v) for v in (0, 3, 6, 9, 12)],
                [(v / 0.3, v) for v in (0.1, 0.2)], xlabel="sample mean")
    for s, p in dist.items():
        u = s / n / 14
        if p * 180 / 0.3 > 0.3:
            d.line([at(u, 0), at(u, p / 0.3)], color=BLUE, lw=9 if n < 8 else 3)
    d.line([at(6 / 14, 0), at(6 / 14, 1)], color=RED, lw=1.5, dash="5 4")
    d.text(x0 + 110, 22, f"n = {n}", size=15, bold=True)
    d.text(x0 + 110, 43, f"standard error {sqrt(14 / n):.2f}", size=13)
d.save(__file__)
