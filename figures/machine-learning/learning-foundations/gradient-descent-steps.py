"""Gradient descent on the two losses of the page machine-learning/learning-foundations/gradient-descent:
(a) L(w) = (5w^2 - 14w + 10)/4 with rates 0.2 and 0.9, (b) f(a, b) = (a^2 + 10 b^2)/2 with rate 0.18."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(720, 370)

# (a) the one-parameter loss
W0, W1, T = -1.0, 4.0, 10.0
P = d.axes(50, 310, 280, 240, [((w - W0) / (W1 - W0), str(w).replace("-", "−")) for w in range(-1, 5)],
           [(v / T, v) for v in (0, 2, 4, 6, 8, 10)], "w", "(a) loss L(w)")
at = lambda w, v: P((w - W0) / (W1 - W0), v / T)
L = lambda w: (5 * w * w - 14 * w + 10) / 4
d.line([at(W0 + 0.05 + i * (W1 - W0 - 0.1) / 80, L(W0 + 0.05 + i * (W1 - W0 - 0.1) / 80)) for i in range(81)], GREY, 2)
for eta, colour, steps in ((0.2, BLUE, 4), (0.9, RED, 2)):
    w, pts = 0.0, []
    for _ in range(steps + 1):
        pts.append(at(w, L(w)))
        w -= eta * (5 * w - 7) / 2
    for p, q in zip(pts, pts[1:]):
        d.line([p, q], colour, 1.5, dash="5 3" if colour == RED else None)
    for p in pts:
        if colour == BLUE:
            d.node(*p, r=4, fill=BLUE, stroke=BLUE)
        else:
            d.box(p[0] - 4, p[1] - 4, 8, 8, fill=RED, stroke=RED)
x, y = at(0, L(0))
d.text(x + 12, y - 16, "start", size=12, anchor="start")
d.text(210, 105, "rate 0.9", size=13, color=RED, anchor="middle")
d.text(210, 121, "diverges", size=13, color=RED, anchor="middle")
d.text(200, 268, "rate 0.2", size=13, color=BLUE)

# (b) level curves and the zigzag
cx, cy, s = 420, 190, 20
d.text(400, 56, "(b) level curves of f(a, b)", size=13, anchor="start")
d.line([(cx - 20, cy), (cx + 285, cy)], GREY, 1)
d.line([(cx, cy - 110), (cx, cy + 110)], GREY, 1)
d.text(cx + 288, cy + 14, "a", size=13)
d.text(cx - 11, cy - 104, "b", size=13)
a, b, path = 10.0, 3.0, []
for _ in range(13):
    path.append((a, b))
    a, b = a - 0.18 * a, b - 0.18 * 10 * b
for a, b in path[:6]:
    v = a * a + 10 * b * b
    # right half of the ellipse
    pts = []
    for i in range(-90, 91):
        t = math.radians(i)
        p = (math.sqrt(v) * math.cos(t), math.sqrt(v / 10) * math.sin(t))
        pts.append((cx + s * p[0], cy - 25 * p[1]))
    d.line(pts, GREY, 1)
d.line([(cx + s * a, cy - 25 * b) for a, b in path], BLUE, 1.8)
for a, b in path:
    d.node(cx + s * a, cy - 25 * b, r=3.5, fill=BLUE, stroke=BLUE)
d.text(cx + s * 10 + 8, cy - 25 * 3 - 12, "start (10, 3)", size=12, anchor="start")
d.text(cx + 140, 325, "rate 0.18: b overshoots at each step,", size=13)
d.text(cx + 140, 343, "a shrinks steadily by the factor 0.82", size=13)
d.save(__file__)
