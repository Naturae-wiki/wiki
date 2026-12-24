"""A colouring of K5 without a one-coloured triangle, and the argument for K6.
Used by discrete-mathematics/combinatorics/ramsey-theory."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

import math

d = Diagram(700, 320)
P = [(160 + 110 * math.cos(math.radians(90 - 72 * i)), 165 - 110 * math.sin(math.radians(90 - 72 * i)))
     for i in range(5)]
for i in range(5):
    d.edge(P[i], P[(i + 1) % 5], color=RED, lw=2.6)
    d.edge(P[i], P[(i + 2) % 5], color=BLUE, lw=1.8, dash="6 4")
for i, p in enumerate(P):
    d.node(*p, i + 1)
d.text(160, 300, "five vertices: no triangle in one colour", size=13)
v, a, b, c = (390, 160), (600, 50), (540, 160), (600, 270)
for q in (a, b, c):
    d.edge(v, q, color=RED, lw=2.6)
for p, q in ((a, b), (b, c)):
    d.edge(p, q, lw=1.8, dash="2 4")
d.edge(a, c, lw=1.8, dash="2 4", bend=22)
for p, s in ((v, "v"), (a, "a"), (b, "b"), (c, "c")):
    d.node(*p, s)
d.text(480, 306, "three red edges at v", size=13)
d.save(__file__)
