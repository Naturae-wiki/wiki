"""Integer solutions of 12x + 21y = 150 on the line, for the page linear-diophantine-equations."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(660, 420)
S = 24
X = lambda x: 190 + S * x
Y = lambda y: 300 - S * y
for i in range(-6, 19):
    for j in range(-4, 11):
        d.node(X(i), Y(j), r=1.3, fill=GREY, stroke=GREY, lw=0.5)
d.line([(X(-6.5), Y(0)), (X(18.7), Y(0))], arrow=True)
d.line([(X(0), Y(-4.5)), (X(0), Y(11.4))], arrow=True)
d.text(X(18.7) + 10, Y(0), "x"); d.text(X(0) + 14, Y(11.3), "y")
f = lambda x: (150 - 12 * x) / 21
d.line([(X(-6), Y(f(-6))), (X(18), Y(f(18)))], color=BLUE, lw=2)
sol = [(x, (150 - 12 * x) // 21) for x in range(-6, 19) if (150 - 12 * x) % 21 == 0]
for x, y in sol:
    ok = x >= 0 and y >= 0
    d.node(X(x), Y(y), r=6, fill=RED if ok else "#ffffff", stroke=RED, lw=2)
    d.text(X(x) + 8, Y(y) - 17, f"({x}, {y})".replace("-", "−"), anchor="start", bold=ok)
(x0, y0), (x1, y1) = sol[1], sol[2]
d.line([(X(x0), Y(y0) + 7), (X(x0), Y(y1)), (X(x1) - 8, Y(y1))], color=INK, dash="5 4", arrow=True)
d.box(X(x0) + 48, Y(y1) + 7, 72, 20, "7 right", fill="#ffffff", stroke="none", size=13)
d.box(X(x0) + 5, Y(y0) + 45, 56, 20, "4 down", fill="#ffffff", stroke="none", size=13)
d.save(__file__)
