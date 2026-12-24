"""Four samples, their cosine-transform coefficients, the rounded coefficients and the reconstruction (step 8).
Used by information-theory/source-coding/lossy-compression."""
import sys
from math import cos, pi, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

x, STEP = [101, 104, 112, 117], 8
row = lambda k: [sqrt((1 if k == 0 else 2) / 4) * cos(pi * (2 * n + 1) * k / 8) for n in range(4)]
X = [sum(a * b for a, b in zip(row(k), x)) for k in range(4)]
q = [round(v / STEP) for v in X]
y = [sum(STEP * q[k] * row(k)[n] for k in range(4)) for n in range(4)]
minus = lambda s: str(s).replace("-", "−")

d = Diagram(720, 330)
for k in range(4):
    cy = 62 + 62 * k
    d.text(20, cy, f"k = {k}", anchor="start", bold=True)
    pts = [(80 + 34 * n, cy - 30 * v) for n, v in enumerate(row(k))]
    d.line([(68, cy), (194, cy)], color=GREY, lw=1)
    for px, py in pts:
        if abs(py - cy) > .1:
            d.line([(px, cy), (px, py)], color=BLUE, lw=2)
        d.node(px, py, r=4, fill=BLUE, stroke=BLUE)
    d.text(262, cy, minus(f"{X[k]:.2f}"), size=15)
    d.box(316, cy - 15, 50, 30, minus(q[k]), fill=PALE["ochre"] if q[k] else "#ffffff", size=15)
d.text(131, 20, "pattern", size=13, bold=True); d.text(262, 20, "coefficient", size=13, bold=True)
d.text(341, 20, "rounded", size=13, bold=True)
at = d.axes(440, 278, 250, 220, [((n + .5) / 4, n) for n in range(4)], [((v - 90) / 30, v) for v in range(90, 121, 5)],
            "sample", "value")
for n in range(4):
    a, b = at((n + .5) / 4, (x[n] - 90) / 30), at((n + .5) / 4, (y[n] - 90) / 30)
    d.node(*a, r=5, fill=INK)
    d.box(b[0] - 5, b[1] - 5, 10, 10, stroke=RED, lw=2)
    up = 1 if y[n] > x[n] else -1
    d.text(a[0], a[1] + 16 * up, x[n], size=12)
    d.text(b[0], b[1] - 16 * up, f"{y[n]:.1f}", size=12, color=RED)
d.save(__file__)
