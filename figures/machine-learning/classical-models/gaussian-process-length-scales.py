"""Gaussian process prediction from f(0) = 1, f(2) = 2 without noise, for three length scales.
Used by machine-learning/classical-models/gaussian-processes."""
import sys
from math import exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, RED, PALE


def predict(x, l):
    k = lambda a, b: exp(-(a - b) ** 2 / (2 * l * l))
    c, u, v = k(0, 2), k(0, x), k(2, x)
    w0, w1 = (u - c * v) / (1 - c * c), (v - c * u) / (1 - c * c)
    return w0 + 2 * w1, sqrt(max(0, 1 - w0 * u - w1 * v))


d = Diagram(760, 270)
lo, hi, ymin, ymax = -2, 4, -2.5, 4
for n, l in enumerate((0.2, 1, 2)):
    x0 = 45 + 243 * n
    P = d.axes(x0, 225, 210, 180, [((t - lo) / (hi - lo), t) for t in (-2, 0, 2, 4)],
               [((t - ymin) / (ymax - ymin), t) for t in (-2, 0, 2, 4)])
    at = lambda x, y: P((x - lo) / (hi - lo), (y - ymin) / (ymax - ymin))
    xs = sorted([lo + (hi - lo) * i / 90 for i in range(91)] + [0, 2])
    pr = [predict(x, l) for x in xs]
    band = [at(x, m + 2 * s) for x, (m, s) in zip(xs, pr)] + [at(x, m - 2 * s) for x, (m, s) in reversed(list(zip(xs, pr)))]
    d.lines.insert(0, '<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in band) + f' Z" fill="{PALE["blue"]}"/>')
    d.line([at(x, m) for x, (m, s) in zip(xs, pr)], color=BLUE, lw=2.2)
    for x, y in ((0, 1), (2, 2)):
        d.node(*at(x, y), r=4.5, fill=RED, stroke=RED)
    d.text(x0 + 105, 22, f"length scale {l}", bold=True)
    d.text(x0 + 105, 257, "x", italic=True)
d.save(__file__)
