"""Example weights and stump of each AdaBoost round on eight points, and the final score.
Used by machine-learning/classical-models/boosting."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import math

y = [1, 1, -1, -1, 1, 1, -1, -1]
w, F = [1 / 8] * 8, [0] * 8
d = Diagram(680, 420)
X = lambda i: 170 + 48 * i
for t, (cut, side) in enumerate([(2, 1), (6, 1), (4, -1)]):
    base = 95 + 95 * t
    h = [side if i < cut else -side for i in range(8)]
    err = sum(v for v, a, b in zip(w, h, y) if a != b)
    a = .5 * math.log((1 - err) / err)
    d.text(20, base - 30, f"round {t + 1}", anchor="start", bold=True)
    d.text(545, base - 38, f"error {err:.3f}", anchor="start", size=13)
    d.text(545, base - 20, f"vote {a:.3f}", anchor="start", size=13)
    d.line([(145, base), (530, base)])
    for i in range(8):
        d.box(X(i) - 15, base - 200 * w[i], 30, 200 * w[i], fill=PALE["red"] if h[i] != y[i] else PALE["blue"])
        d.text(X(i), base - 200 * w[i] - 9, f"{w[i]:.3f}", size=12)
        if h[i] != y[i]:
            d.text(X(i), base + 10, "×", bold=True, color=RED)
        F[i] += a * h[i]
    xc = X(cut) - 24
    d.line([(xc, base - 72), (xc, base + 8)], dash="4 3", color=GREY)
    w = [v * math.exp(-a * b * c) for v, b, c in zip(w, h, y)]
    w = [v / sum(w) for v in w]
for lab, yy, vals in [("point", 320, range(1, 9)), ("label", 347, ["+1" if v > 0 else "−1" for v in y]),
                      ("final score", 374, [f"{v:+.2f}".replace("-", "−") for v in F])]:
    d.text(20, yy, lab, anchor="start", bold=True)
    for i, v in enumerate(vals):
        d.text(X(i), yy, v, size=13)
d.text(20, 404, "Bar height is the weight during the round; × marks a point the stump gets wrong; dashed line: its cut.",
       size=12, anchor="start")
d.save(__file__)
