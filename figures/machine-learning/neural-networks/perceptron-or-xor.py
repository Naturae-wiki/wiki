"""Left: the line learned by the perceptron rule for OR, computed here. Right: why XOR has no such line.
Used by machine-learning/neural-networks/perceptron."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

X = [(0, 0), (0, 1), (1, 0), (1, 1)]
OR, XOR = (-1, 1, 1, 1), (-1, 1, 1, -1)
w, clean = [0, 0, 0], False
while not clean:
    clean = True
    for (a, b), y in zip(X, OR):
        if y * (w[0] + w[1] * a + w[2] * b) <= 0:
            w = [w[0] + y, w[1] + y * a, w[2] + y * b]
            clean = False

S = 150
d = Diagram(660, 330)


def px(k, x, y):
    return 85 + 325 * k + S * x, 245 - S * y


for k, (name, ys) in enumerate((("OR: a line separates the classes", OR), ("XOR: the segments cross", XOR))):
    x0, y0 = px(k, -0.3, -0.3)
    d.line([(x0, y0 - 1.62 * S), (x0, y0), (x0 + 1.62 * S, y0)])
    for t in (0, 1):
        d.text(px(k, t, 0)[0], y0 + 15, t)
        d.text(x0 - 14, px(k, 0, t)[1], t)
    d.text(x0 + 1.55 * S, y0 + 15, "x₁")
    d.text(x0 - 14, y0 - 1.55 * S, "x₂")
    d.text(x0 + 0.8 * S, 20, name, bold=True)
    for p, y in zip(X, ys):
        d.node(*px(k, *p), "+" if y > 0 else "−", r=13, bold=True, size=18,
               fill=PALE["blue"] if y > 0 else PALE["red"], stroke=BLUE if y > 0 else RED)
line = lambda x: (-w[0] - w[1] * x) / w[2]
d.line([px(0, x, line(x)) for x in (-0.22, 0.75)], lw=2.5)
m = px(0, 0.25, line(0.25))
d.line([m, (m[0] + 30 * w[1] / 2, m[1] - 30 * w[2] / 2)], color=GREEN, lw=2.5, arrow=True)
d.text(m[0] + 38, m[1] - 36, "(w₁, w₂)", color=GREEN, anchor="start")
d.line([px(1, 0, 1), px(1, 1, 0)], color=BLUE, lw=2)
d.line([px(1, 0, 0), px(1, 1, 1)], color=RED, lw=2, dash="7 4")
d.node(*px(1, .5, .5), r=5, fill=INK)
d.text(px(1, .5, .5)[0] + 16, px(1, .5, .5)[1], "(½, ½)", anchor="start")
d.save(__file__)
