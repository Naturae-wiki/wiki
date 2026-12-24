"""(a) The seven labelled points and the query of the page machine-learning/classical-models/k-nearest-neighbours,
with the circles that hold 1, 3 and 5 neighbours. (b) Edge of the cube that holds 1% of uniform data."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

A, B, q = [(3, 4), (1, 1), (0, 1), (0, 0)], [(5, 3), (4, 5), (6, 4)], (3, 3)
d = Diagram(720, 360)
s, x0, y0 = 40, 60, 305
at = lambda x, y: (x0 + s * x, y0 - s * y)
d.line([at(-.4, -.4), at(6.8, -.4)]); d.line([at(-.4, -.4), at(-.4, 6.5)])
for i in range(7):
    d.text(*at(i, -.75), i, size=12); d.text(*at(-.75, i), i, size=12)
dist = sorted(math.dist(p, q) for p in A + B)
for k, c, da in ((1, INK, None), (3, INK, "5 3"), (5, INK, "2 3")):
    r = dist[k - 1] * s + 9
    X, Y = at(*q)
    e = f' stroke-dasharray="{da}"' if da else ""
    d.shapes.append(f'<circle cx="{X}" cy="{Y}" r="{r:.1f}" fill="none" stroke="{GREY}" stroke-width="1.5"{e}/>')
    t = math.radians(322)
    d.text(X + (r + 23) * math.cos(t), Y - (r + 11) * math.sin(t), f"k = {k}", size=12)
for p in A: d.node(*at(*p), "A", r=10, fill=PALE["blue"], size=12)
for p in B:
    X, Y = at(*p); d.box(X - 9, Y - 9, 18, 18, "B", fill=PALE["ochre"], size=12)
X, Y = at(*q)
d.box(X - 5, Y - 5, 10, 10, fill=RED, stroke=RED)
d.text(X + 11, Y, "query", size=12, color=RED, anchor="start")
d.text(20, 18, "(a) seven examples and a query", size=13, anchor="start")
P = d.axes(420, 290, 270, 225, [(v / 100, v) for v in (0, 20, 40, 60, 80, 100)], [(v / 5, f"{v / 5:g}") for v in range(6)],
           "number of dimensions d", "(b) edge of a cube with 1% of the volume")
d.line([P(k / 100, .01 ** (1 / k)) for k in range(1, 101)], BLUE, 2)
for k in (2, 10, 100):
    p = P(k / 100, .01 ** (1 / k))
    d.node(*p, r=4, fill=BLUE, stroke=BLUE)
    d.text(p[0] + (10 if k < 100 else 2), p[1] + (4 if k < 100 else 18), f"d = {k}: {.01 ** (1 / k):.2f}", size=12, anchor="start" if k < 100 else "end")
d.save(__file__)
