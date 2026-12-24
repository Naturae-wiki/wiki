"""Logistic regression on x = 0, 1, 2, 3. (a) Fitted probability for labels 0, 1, 0, 1.
(b) Mean loss against the weight w on the line b = -1.5 w, for those labels and for the separable
labels 0, 0, 1, 1. Used by machine-learning/classical-models/logistic-regression."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

sig = lambda z: 1 / (1 + math.exp(-z))
xs, mixed, sep = [0, 1, 2, 3], [0, 1, 0, 1], [0, 0, 1, 1]
loss = lambda w, b, ys: -sum(math.log(sig(w * x + b) if y else 1 - sig(w * x + b)) for x, y in zip(xs, ys)) / 4
w = b = 0.0
for _ in range(5000):
    e = [sig(w * x + b) - y for x, y in zip(xs, mixed)]
    w, b = w - 0.3 * sum(a * x for a, x in zip(e, xs)) / 4, b - 0.3 * sum(e) / 4

d = Diagram(720, 340)
P = d.axes(50, 275, 270, 210, [((x + 2) / 7, str(x).replace("-", "−")) for x in range(-2, 6)], [(v, f"{v:g}") for v in (0, .25, .5, .75, 1)],
           "x", "(a) probability of class 1")
at = lambda x, p: P((x + 2) / 7, p)
d.line([at(-2 + i * 7 / 80, sig(w * (-2 + i * 7 / 80) + b)) for i in range(81)], BLUE, 2)
xb = -b / w
d.line([at(xb, 0), at(xb, 1)], GREY, 1.2, dash="4 3")
d.text(at(xb, 0)[0] + 7, 245, "boundary", size=12, anchor="start")
d.text(at(xb, 0)[0] + 7, 260, f"x = {xb:.1f}", size=12, anchor="start")
for x, y in zip(xs, mixed):
    p = at(x, y)
    if y:
        d.box(p[0] - 5, p[1] - 5, 10, 10, fill=OCHRE)
    else:
        d.node(*p, r=5.5, fill="#ffffff", lw=2)
Q = d.axes(420, 275, 270, 210, [(v / 6, v) for v in range(7)], [(v / 1.25, f"{v:g}") for v in (0, .25, .5, .75, 1, 1.25)],
           "weight w (with b = −1.5w)", "(b) mean loss")
at = lambda u, v: Q(u / 6, v / 1.25)
top = [6 * i / 90 for i in range(91)]
d.line([at(u, loss(u, -1.5 * u, mixed)) for u in top if loss(u, -1.5 * u, mixed) <= 1.25], BLUE, 2)
d.line([at(u, loss(u, -1.5 * u, sep)) for u in top], RED, 2, dash="6 3")
p = at(w, loss(w, b, mixed))
d.node(*p, r=5, fill=BLUE)
d.text(p[0] + 8, p[1] + 16, f"minimum at w = {w:.2f}", size=12, color=BLUE, anchor="start")
d.text(560, 95, "labels 0, 1, 0, 1", size=13, color=BLUE, anchor="end")
d.text(688, 222, "labels 0, 0, 1, 1:", size=13, color=RED, anchor="end")
d.text(688, 238, "no minimum", size=13, color=RED, anchor="end")
d.save(__file__)
