"""Joint distribution of a die roll N and the heads H in N coin tosses, with both conditional means.
Used by probability-and-statistics/probability/conditional-expectation."""
import math, sys
from math import comb
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(680, 440)
f = d.axes(60, 385, 400, 350, [((n - .5) / 6, n) for n in range(1, 7)], [((h + .5) / 7.2, h) for h in range(7)],
           "N, result of the die", "H, number of heads")
P = lambda n, h: f((n - .5) / 6, (h + .5) / 7.2)
p = {(n, h): comb(n, h) / 6 / 2 ** n for n in range(1, 7) for h in range(n + 1)}
for (n, h), q in p.items():
    d.node(*P(n, h), r=round(math.sqrt(q) * 78, 1), fill=PALE["grey"], stroke=GREY, lw=1)
col = [P(n, sum(h * q for (m, h), q in p.items() if m == n) * 6) for n in range(1, 7)]
row = [P(sum(n * q for (n, k), q in p.items() if k == h) / sum(q for (n, k), q in p.items() if k == h), h) for h in range(7)]
def path(pts, c, dash=""):
    d.shapes.append('<path d="M' + " L".join("%.1f %.1f" % a for a in pts) + f'" fill="none" stroke="{c}" stroke-width="2"{dash}/>')
def sq(x, y): d.box(x - 5, y - 5, 10, 10, fill=BLUE, stroke=BLUE)
def dia(x, y): d.shapes.append(f'<path d="M{x - 7:.1f} {y:.1f} L{x:.1f} {y - 7:.1f} L{x + 7:.1f} {y:.1f} L{x:.1f} {y + 7:.1f} Z" fill="{RED}"/>')
path(col, BLUE); path(row, RED, ' stroke-dasharray="6 4"')
for a in col: sq(*a)
for a in row: dia(*a)
sq(490, 120); d.text(506, 120, "mean of H given N = n", color=BLUE, anchor="start", size=13)
dia(490, 150); d.text(506, 150, "mean of N given H = h", color=RED, anchor="start", size=13)
d.node(490, 180, r=8, fill=PALE["grey"], stroke=GREY, lw=1); d.text(506, 180, "area: P(N = n, H = h)", anchor="start", size=13)
d.save(__file__)
