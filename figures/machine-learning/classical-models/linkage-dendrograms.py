"""Dendrograms of 0, 1, 3, 8, 12, 19 under single and complete linkage, computed.
Used by machine-learning/classical-models/hierarchical-and-density-based-clustering."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
P = [0, 1, 3, 8, 12, 19]
d = Diagram(700, 330)
for k, (name, link) in enumerate([("single linkage", min), ("complete linkage", max)]):
    x0 = 60 + 340 * k
    at = d.axes(x0, 260, 280, 200, [], [(v / 20, str(v)) for v in range(0, 21, 5)], "", "merge distance")
    d.text(x0 + 170, 22, name, bold=True)
    px = lambda v: x0 + 20 + 12.5 * v
    cl = [((v,), px(v), 0) for v in P]
    for v in P:
        d.text(px(v), 275, v, size=13)
    while len(cl) > 1:
        h, a, b = min((link(abs(u - v) for u in a[0] for v in b[0]), a, b)
                      for i, a in enumerate(cl) for b in cl[i + 1:])
        Y = lambda q: at(0, q / 20)[1]
        d.line([(a[1], Y(a[2])), (a[1], Y(h)), (b[1], Y(h)), (b[1], Y(b[2]))], color=BLUE, lw=2)
        d.text(b[1] + 6, Y(h), h, size=12, anchor="start")
        cl = sorted([c for c in cl if c not in (a, b)] + [(a[0] + b[0], (a[1] + b[1]) / 2, h)])
d.text(350, 308, "data values along the bottom", size=13)
d.save(__file__)
