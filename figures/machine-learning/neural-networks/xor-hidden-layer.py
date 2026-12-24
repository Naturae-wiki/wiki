"""The four XOR inputs in the input plane and in the plane of the two hidden ReLU units, where a line works.
Used by machine-learning/neural-networks/multilayer-neural-networks."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

relu = lambda z: max(z, 0)
X = [(0, 0), (0, 1), (1, 0), (1, 1)]
H = {}
for a, b in X:
    H.setdefault((relu(a + b), relu(a + b - 1)), []).append((a, b))
S = 105
d = Diagram(700, 270)


def panel(x0, wide, xl, yl, title):
    d.line([(x0 - 30, 60), (x0 - 30, 232), (x0 + wide * S + 40, 232)])
    for t in range(wide + 1):
        d.text(x0 + t * S, 247, t)
    for t in (0, 1):
        d.text(x0 - 44, 200 - t * S, t)
    d.text(x0 + wide * S + 32, 249, xl)
    d.text(x0 - 46, 64, yl)
    d.text(x0 - 40, 22, title, bold=True, anchor="start")


def mark(x, y, plus):
    d.node(x, y, "+" if plus else "−", r=13, size=18, bold=True, fill=PALE["blue" if plus else "red"],
           stroke=BLUE if plus else RED)


panel(70, 1, "x₁", "x₂", "Input plane")
for a, b in X:
    mark(70 + S * a, 200 - S * b, a != b)
d.line([(235, 145), (305, 145)], arrow=True, lw=2)
d.text(270, 128, "hidden layer", size=13)
panel(390, 2, "h₁", "h₂", "Hidden plane")
for (p, q), src in H.items():
    x, y = 390 + S * p, 200 - S * q
    mark(x, y, p - 2 * q > .5)
    label = " and ".join(f"({a}, {b})" for a, b in src)
    if p == 1:
        d.text(x + 20, y, label, size=13, anchor="start")
    else:
        d.text(x, y - 24, label, size=13)
line = lambda q: (390 + S * (.5 + 2 * q), 200 - S * q)
d.line([line(-.22), line(1.08)], lw=2.5, color=GREEN)
d.text(line(.5)[0] - 12, line(.5)[1] - 14, "h₁ − 2h₂ = ½", color=GREEN, anchor="end")
d.save(__file__)
