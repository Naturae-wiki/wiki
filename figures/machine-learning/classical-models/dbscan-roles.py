"""Core, border and noise points of a 13-point example, eps 1.5 and minPts 4, computed.
Used by machine-learning/classical-models/hierarchical-and-density-based-clustering."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import math

P = [(1, 1), (1, 2), (2, 1), (2, 2), (3, 3), (5, 4), (5, 5), (6, 4), (6, 5), (7, 6), (7, 3), (8, 1), (2, 5)]
near = {p: [q for q in P if math.dist(p, q) <= 1.5] for p in P}
core = [p for p in P if len(near[p]) >= 4]
d = Diagram(640, 360)
S = 47
at = lambda x, y: (30 + S * x, 335 - S * y)
for p in core:
    for q in near[p]:
        if q != p:
            d.line([at(*p), at(*q)], color=GREY)
d.shapes.append('<circle cx="%d" cy="%d" r="%.1f" fill="none" stroke="%s" stroke-dasharray="5 4"/>' % (*at(2, 2), 1.5 * S, BLUE))
for p in P:
    x, y = at(*p)
    if p in core:
        d.node(x, y, len(near[p]), r=12, fill=PALE["blue"], lw=2.5, size=12)
    elif any(q in core for q in near[p]):
        d.node(x, y, len(near[p]), r=12, size=12)
    else:
        d.box(x - 10, y - 10, 20, 20, len(near[p]), stroke=RED, dash="3 2", size=12)
d.node(460, 90, r=12, fill=PALE["blue"], lw=2.5)
d.text(482, 90, "core point", anchor="start")
d.node(460, 125, r=12)
d.text(482, 125, "border point", anchor="start")
d.box(450, 150, 20, 20, stroke=RED, dash="3 2")
d.text(482, 160, "noise", anchor="start")
d.text(450, 200, "Number: points within", size=13, anchor="start")
d.text(450, 218, "1.5, itself included.", size=13, anchor="start")
d.text(450, 244, "Dashed circle: radius", size=13, anchor="start")
d.text(450, 262, "1.5 around (2, 2).", size=13, anchor="start")
d.save(__file__)
