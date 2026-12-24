"""Samples, covariance ellipses, eigenvector axes and regression line of N((1,2), [[5,2],[2,2]]).
Used by probability-and-statistics/probability/multivariate-gaussian-distribution."""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY

d = Diagram(680, 480)
S = 42  # pixels per unit on both axes
X0, Y0 = -6, -3
f = d.axes(50, 440, 14 * S, 10 * S, [((x - X0) / 14, x) for x in range(-6, 9, 2)], [((y - Y0) / 10, y) for y in range(-2, 8, 2)], "", "")
P = lambda x, y: f((x - X0) / 14, (y - Y0) / 10)
r5 = math.sqrt(5)
u, v = (2 / r5, 1 / r5), (-1 / r5, 2 / r5)
at = lambda a, b: P(1 + a * math.sqrt(6) * u[0] + b * v[0], 2 + a * math.sqrt(6) * u[1] + b * v[1])
random.seed(3)
for _ in range(300):
    p = at(random.gauss(0, 1), random.gauss(0, 1))
    if 52 < p[0] < 640 and 20 < p[1] < 438:
        d.node(*p, r=1.8, fill=GREY, stroke=GREY, lw=0)
for c in (1, 2):
    d.shapes.append('<path d="M' + " L".join("%.1f %.1f" % at(c * math.cos(t * math.pi / 60), c * math.sin(t * math.pi / 60)) for t in range(121)) + f'" fill="none" stroke="{BLUE}" stroke-width="2"/>')
def arrow(a, b):
    p, q = at(0, 0), at(a, b)
    d.shapes.append('<path d="M%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="2.5"/>' % (*p, *q, INK))
    d._head(*q, math.atan2(q[1] - p[1], q[0] - p[0]), INK, 11)
arrow(1, 0); arrow(0, 1)
m = lambda x: 2 + .4 * (x - 1)
a, b = P(-5.5, m(-5.5)), P(7.6, m(7.6))
d.shapes.append('<path d="M%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="2" stroke-dasharray="7 4"/>' % (*a, *b, RED))
d.text(640, P(0, 5.9)[1], "mean of x₂ given x₁", color=RED, anchor="end", size=13)
d.text(640, P(0, 5.5)[1], "(slope 0.4)", color=RED, anchor="end", size=13)
x, y = P(1, 6.1); d.text(x, y, "c = 2 (86.5% inside)", color=BLUE)
x, y = P(-2, 5.0); d.text(x, y, "c = 1 (39.3% inside)", color=BLUE)
d.line([(x + 30, y + 10), at(math.cos(2), math.sin(2))], color=BLUE, lw=1)
x, y = P(1, 6.1); d.line([(x, y + 10), at(2 * math.cos(1.3), 2 * math.sin(1.3))], color=BLUE, lw=1)
d.text(655, 440, "x₁"); d.text(50, 10, "x₂")
d.save(__file__)
