"""Empirical risk minimisation in two cases: (a) four points, the least-squares line through the origin and its
errors; (b) eight labelled points on a line and the number of training errors for each threshold.
Used by content/machine-learning/learning-foundations/supervised-learning.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

X, Y = [1, 2, 3, 4], [2, 3, 5, 8]
w = sum(a * b for a, b in zip(X, Y)) / sum(a * a for a in X)
d = Diagram(740, 370)
d.text(20, 20, "(a) Regression: choose the slope", anchor="start", bold=True)
at = d.axes(50, 310, 270, 230, [(i / 5, i) for i in range(6)], [(i / 9, i) for i in range(0, 10, 2)], "x", "y")
d.line([at(0, 0), at(4.6 / 5, 4.6 * w / 9)], color=BLUE, lw=2.5)
for a, b in zip(X, Y):
    d.line([at(a / 5, b / 9), at(a / 5, a * w / 9)], color=RED, lw=2.5, dash="4 3")
    d.node(*at(a / 5, b / 9), r=5, fill=OCHRE)
    side = 1 if a != 4 else -1
    x, y = at(a / 5, (b + a * w) / 18)
    d.text(x + (10 if a in (2, 3) else -10), y + (4 if a in (2, 3) else -4), f"{b - a * w:+.2f}".replace("-", "−"), color=RED, size=13,
           anchor="start" if a in (2, 3) else "end")
d.text(*at(.06, .93), f"line y = {w:.3f} x", color=BLUE, anchor="start")

d.text(390, 20, "(b) Classification: choose the threshold", anchor="start", bold=True)
X, Y = range(1, 9), [0, 1, 0, 0, 1, 1, 0, 1]
at = d.axes(420, 310, 290, 160, [(i / 9, i) for i in range(1, 9)], [(i / 5, i) for i in range(0, 6)],
            "threshold t, same scale as x", "training errors")
err = [sum((x > k + .5) != y for x, y in zip(X, Y)) for k in range(9)]
pts = []
for k, e in enumerate(err):
    pts += [at(k / 9, e / 5), at((k + 1) / 9, e / 5)]
d.line(pts, color=BLUE, lw=2.5)
for x, y in zip(X, Y):
    d.node(at(x / 9, 0)[0], 80, y, r=12, fill=PALE["ochre"] if y else "#ffffff", size=13)
d.text(420, 52, "labels of the points at x = 1 to 8", anchor="start", size=13)
d.text(at(4.5 / 9, 0)[0], at(0, 1.2 / 5)[1], "best", color=BLUE, size=13)
d.save(__file__)
assert err == [4, 3, 4, 3, 2, 3, 4, 3, 4]
