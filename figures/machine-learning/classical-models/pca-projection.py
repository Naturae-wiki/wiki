"""Five centred points, the principal axes computed from their covariance matrix, and the projections
on the first axis. Used by machine-learning/classical-models/principal-component-analysis."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import math

A = [(1, 4), (15, 2), (20, 12), (31, 14), (33, 28)]
n = len(A)
mx, my = (sum(p[i] for p in A) / n for i in (0, 1))
sxx = sum((x - mx) ** 2 for x, y in A) / (n - 1)
syy = sum((y - my) ** 2 for x, y in A) / (n - 1)
sxy = sum((x - mx) * (y - my) for x, y in A) / (n - 1)
root = math.hypot((sxx - syy) / 2, sxy)
lam = [(sxx + syy) / 2 + root, (sxx + syy) / 2 - root]
v = (sxy, lam[0] - sxx)
v = (v[0] / math.hypot(*v), v[1] / math.hypot(*v))

S = 11
d = Diagram(620, 430)
d.axes(60, 380, 40 * S, 31 * S, [(t / 40, t) for t in range(0, 41, 10)],
       [(t / 31, t) for t in range(0, 31, 10)], "first variable", "second variable")


def px(x, y):
    return 60 + S * x, 380 - S * y


d.line([px(mx + t * v[0], my + t * v[1]) for t in (-24.5, 24.5)], color=GREY, dash="6 4")
for x, y in A:
    t = (x - mx) * v[0] + (y - my) * v[1]
    q = (mx + t * v[0], my + t * v[1])
    if math.dist(q, (x, y)) > 0.1:
        d.line([px(x, y), px(*q)], color=OCHRE, lw=2)
        d.box(px(*q)[0] - 4, px(*q)[1] - 4, 8, 8, fill="#ffffff", stroke=OCHRE, lw=2)
    d.node(*px(x, y), r=5, fill=INK)
for length, w, c, name, off in ((lam[0] ** .5, v, RED, "v₁", (4, -24)), (lam[1] ** .5, (-v[1], v[0]), BLUE, "v₂", (-14, -10))):
    tip = px(mx + length * w[0], my + length * w[1])
    d.line([px(mx, my), tip], color=c, lw=3, arrow=True)
    d.text(tip[0] + off[0], tip[1] + off[1], name, color=c, bold=True, size=16)
d.text(*[a + b for a, b in zip(px(mx, my), (12, 20))], "mean", size=13, anchor="start")
d.node(395, 300, r=5, fill=INK)
d.text(410, 300, "data point", size=13, anchor="start")
d.box(391, 321, 8, 8, stroke=OCHRE, lw=2)
d.text(410, 325, "its projection on the first axis", size=13, anchor="start")
d.line([(384, 350), (404, 350)], color=OCHRE, lw=2)
d.text(410, 350, "what the projection loses", size=13, anchor="start")
d.save(__file__)
