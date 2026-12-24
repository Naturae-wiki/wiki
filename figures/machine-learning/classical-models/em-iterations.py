"""Mixture density and memberships after 0, 1 and 40 EM steps on the data 0, 1, 3, 6, 7.
Used by machine-learning/classical-models/gaussian-mixtures-and-the-em-algorithm."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import math

X = [0, 1, 3, 6, 7]
pi, m, v = [.5, .5], [1, 5], [4, 4]
pdf = lambda x, k: pi[k] * math.exp(-(x - m[k]) ** 2 / 2 / v[k]) / math.sqrt(2 * math.pi * v[k])
d = Diagram(740, 300)
panel = 0
for step in range(41):
    r = [pdf(x, 1) / (pdf(x, 0) + pdf(x, 1)) for x in X]
    if step in (0, 1, 40):
        x0 = 45 + 240 * panel
        at = d.axes(x0, 210, 195, 150, [((x + 3) / 14, str(x)) for x in range(-2, 11, 2)],
                    [(q / .5, f"{q}") for q in (0, .25, .5)], "x")
        L = sum(math.log(pdf(x, 0) + pdf(x, 1)) for x in X)
        d.text(x0 + 97, 20, f"after {step} step" + ("" if step == 1 else "s"), bold=True)
        d.text(x0 + 97, 40, f"log-likelihood −{-L:.2f}", size=13)
        for k, col, dash in ((0, OCHRE, "5 3"), (1, BLUE, None)):
            d.line([at(i / 140, pdf(i / 10 - 3, k) / .5) for i in range(141)], color=col, lw=2, dash=dash)
        for x, q in zip(X, r):
            px, _ = at((x + 3) / 14, 0)
            d.box(px - 5, 256, 10, 30, fill="#ffffff", lw=1)
            d.box(px - 5, 286 - 30 * q, 10, 30 * q, fill=BLUE, lw=0)
        panel += 1
    n = [sum(1 - q for q in r), sum(r)]
    w = [[1 - q for q in r], r]
    pi = [c / 5 for c in n]
    m = [sum(a * x for a, x in zip(w[k], X)) / n[k] for k in (0, 1)]
    v = [sum(a * (x - m[k]) ** 2 for a, x in zip(w[k], X)) / n[k] for k in (0, 1)]
d.save(__file__)
