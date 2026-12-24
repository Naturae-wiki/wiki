"""Left: the best yes/no questions for probabilities 1/2, 1/4, 1/8, 1/8, needing 1.75 questions on average.
Right: the binary entropy function, computed. Used by information-theory/information-and-entropy/shannon-entropy."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

from math import log2
d = Diagram(760, 330)
qs = [("Is it A?", 70, 50), ("Is it B?", 140, 125), ("Is it C?", 210, 200)]
leaf = [("A", "1/2", 1), ("B", "1/4", 2), ("C", "1/8", 3)]
for i, (q, x, y) in enumerate(qs):
    d.box(x - 10, y - 16, 84, 32, q, fill=PALE["blue"], r=6)
    d.line([(x + 10, y + 16), (x - 14, y + 58)], arrow=True)
    d.text(x - 20, y + 34, "yes", size=12, color=GREY)
    d.node(x - 20, y + 75, leaf[i][0], r=16, fill=PALE["ochre"], bold=True)
    d.text(x - 20, y + 103, f"{leaf[i][1]}, {leaf[i][2]} q.", size=12)
    if i < 2:
        d.line([(x + 55, y + 16), (x + 90, y + 57)], arrow=True)
    else:
        d.line([(x + 55, y + 16), (x + 84, y + 58)], arrow=True)
        d.node(x + 92, y + 75, "D", r=16, fill=PALE["ochre"], bold=True)
        d.text(x + 92, y + 103, "1/8, 3 q.", size=12)
    d.text(x + 90, y + 34, "no", size=12, color=GREY)
h = lambda p: 0 if p in (0, 1) else -p * log2(p) - (1 - p) * log2(1 - p)
f = d.axes(430, 270, 300, 215, [(0, "0"), (.1, "0.1"), (.25, "0.25"), (.5, "0.5"), (.75, "0.75"), (1, "1")],
           [(0, "0"), (.25, "0.25"), (.5, "0.5"), (.75, "0.75"), (1, "1")], "probability p of heads", "H(p) in bits")
d.line([f(i / 100, h(i / 100)) for i in range(101)], color=BLUE, lw=2.5)
for p, dx, dy, a in ((.5, 0, -12, "middle"), (.25, 12, 10, "start"), (.1, 12, 8, "start")):
    x, y = f(p, h(p))
    d.node(x, y, r=4, fill=RED, stroke=RED)
    d.text(x + dx, y + dy, f"{h(p):.3f}", size=13, anchor=a)
d.save(__file__)
