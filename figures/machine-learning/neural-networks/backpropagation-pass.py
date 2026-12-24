"""Forward values and backward derivatives of the 2-2-1 network of the worked example, computed here.
Used by machine-learning/neural-networks/backpropagation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import math

s = lambda t: 1 / (1 + math.exp(-t))
x, y = (1, 2), 1
W1, W2 = ((2, -1), (1, 0)), (2, -1)
z = [sum(w * a for w, a in zip(row, x)) for row in W1]
h = [s(t) for t in z]
o = sum(w * a for w, a in zip(W2, h))
p = s(o)
L = -math.log(p)
do = p - y
dz = [w * do * a * (1 - a) for w, a in zip(W2, h)]
f = lambda v: f"{v:.3f}".replace("-", "−")
g = lambda v: str(v).replace("-", "−")

d = Diagram(760, 330)
X, Y = (60, 235, 430, 600), (90, 225)
R = 30
for i in (0, 1):
    d.node(X[0], Y[i], g(x[i]), r=R, fill=PALE["grey"], size=15)
    d.text(X[0], Y[i] - 43, f"x{'₁₂'[i]}", bold=True)
    for j in (0, 1):
        d.edge((X[0], Y[j]), (X[1] , Y[i]), r=R, arrow=True, color=GREY)
        t = .27
        yy = Y[j] + t * (Y[i] - Y[j])
        d.text(X[0] + t * (X[1] - X[0]) + (4 if i != j else 0), yy + (-12 if j == 0 else 14) * (1 if i == j else -1), g(W1[i][j]), size=13)
    d.node(X[1], Y[i], f(h[i]), r=R, fill=PALE["blue"], size=15)
    d.text(X[1], Y[i] - 43, f"z{'₁₂'[i]} = {g(z[i])},  h{'₁₂'[i]}", bold=True)
    d.text(X[1], Y[i] + 46, f"∂L/∂z{'₁₂'[i]} = {f(dz[i])}", color=RED)
    d.edge((X[1], Y[i]), (X[2], 157), g(W2[i]), r=R, arrow=True, color=GREY, gap=14 if i == 0 else -14)
d.node(X[2], 157, f(p), r=R, fill=PALE["blue"], size=15)
d.text(X[2], 114, f"o = {f(o)},  p", bold=True)
d.text(X[2], 203, f"∂L/∂o = {f(do)}", color=RED)
d.edge((X[2], 157), (X[3], 157), r=R, arrow=True, color=GREY)
d.node(X[3], 157, f(L), r=R, fill=PALE["ochre"], size=15)
d.text(X[3], 114, "loss L, for y = 1", bold=True)
d.line([(210, 25), (460, 25)], arrow=True, lw=2)
d.text(470, 25, "forward: values", anchor="start")
d.line([(460, 306), (210, 306)], arrow=True, lw=2, color=RED)
d.text(470, 306, "backward: derivatives of L", anchor="start", color=RED)
d.save(__file__)
