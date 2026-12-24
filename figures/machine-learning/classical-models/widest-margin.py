"""(a) The five points, the widest strip and its support vectors. (b) Three points on a line lifted to
(x, x^2), where a straight line separates them. Used by machine-learning/classical-models/support-vector-machines."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

plus, minus = [(3, 3), (4, 3), (2, 5)], [(1, 1), (0, 1)]
w, b = (.5, .5), -2
d = Diagram(720, 360)
s, x0, y0 = 48, 60, 300
at = lambda x, y: (x0 + s * x, y0 - s * y)
d.line([at(-.4, -.3), at(5.3, -.3)]); d.line([at(-.4, -.3), at(-.4, 5.4)])
for i in range(6):
    d.text(*at(i, -.6), i, size=12); d.text(*at(-.7, i), i, size=12)
f = lambda p: w[0] * p[0] + w[1] * p[1] + b
seg = lambda c: [at(max(-.3, c - 5.3), min(5.3, c + .3)), at(min(5.1, c + .2), max(-.2, c - 5.1))]
poly = seg(2) + seg(6)[::-1]
d.lines.insert(0, f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in poly)} Z" fill="{PALE["grey"]}"/>')
for c, dash, lw in ((2, "5 3", 1.3), (4, None, 2), (6, "5 3", 1.3)):
    d.line(seg(c), INK, lw, dash=dash)
d.line([at(1, 1), at(3, 3)], GREEN, 1.8)
d.text(*at(.4, 4), "width 2√2", size=12, color=GREEN, anchor="start")
for p in plus + minus:
    sv = abs(abs(f(p)) - 1) < 1e-9
    X, Y = at(*p)
    if sv: d.node(X, Y, r=14, fill="none", stroke=GREEN, lw=2)
    if p in plus: d.box(X - 8, Y - 8, 16, 16, "+", fill=PALE["ochre"], size=13)
    else: d.node(X, Y, "−", r=8.5, fill=PALE["blue"], size=13)
    d.text(X + (18 if p[0] else 0), Y - (14 if p[0] else 20), f"{f(p):+.1f}".replace("-", "−"), size=12, anchor="start" if p[0] else "middle")
d.text(20, 18, "(a) widest strip; numbers are w·x + b", size=13, anchor="start")
P = d.axes(420, 290, 270, 225, [((v + 1.5) / 3, f"{v:g}".replace("-", "−")) for v in (-1, 0, 1)],
           [(v / 2, f"{v:g}") for v in (0, .5, 1, 1.5, 2)], "x", "(b) x², the added coordinate")
at = lambda x, y: P((x + 1.5) / 3, y / 2)
d.line([at(-1.41 + i * 2.82 / 60, (-1.41 + i * 2.82 / 60) ** 2) for i in range(61)], GREY, 1.5)
d.line([at(-1.5, .5), at(1.5, .5)], INK, 2)
d.line([at(-1.5, 1), at(1.5, 1)], INK, 1.2, dash="5 3")
d.text(*at(1.45, .62), "x² = 0.5", size=13, anchor="end")
r = math.sqrt(.5)
for t in (-r, r):
    d.line([at(t, .5), at(t, 0)], RED, 1.3, dash="3 3")
    d.text(at(t, 0)[0] + (6 if t > 0 else -6), at(t, .2)[1], f"{t:+.2f}".replace("-", "−"), size=12, color=RED, anchor="start" if t > 0 else "end")
for v in (-1, 1):
    X, Y = at(v, 1); d.box(X - 8, Y - 8, 16, 16, "+", fill=PALE["ochre"], size=13)
d.node(*at(0, 0), "−", r=8.5, fill=PALE["blue"], size=13)
d.save(__file__)
