"""Least squares for the points (0,1), (1,3), (2,4), (3,4), computed from the normal equations, and the
right triangle of the projection drawn to scale. Used by machine-learning/classical-models/linear-regression."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

xs, ys = [0, 1, 2, 3], [1, 3, 4, 4]
n, sx, sy = len(xs), sum(xs), sum(ys)
sxx, sxy = sum(x * x for x in xs), sum(x * y for x, y in zip(xs, ys))
w = (n * sxy - sx * sy) / (n * sxx - sx * sx)
b = (sy - w * sx) / n
fit = [w * x + b for x in xs]
m = sy / n
total = math.sqrt(sum((y - m) ** 2 for y in ys))
expl = math.sqrt(sum((f - m) ** 2 for f in fit))
res = math.sqrt(sum((y - f) ** 2 for y, f in zip(ys, fit)))

d = Diagram(720, 340)
P = d.axes(50, 280, 270, 215, [((x + 0.4) / 3.9, x) for x in range(4)], [(y / 5, y) for y in range(6)], "x", "(a) y")
at = lambda x, y: P((x + 0.4) / 3.9, y / 5)
d.line([at(0, b), at(3.4, w * 3.4 + b)], BLUE, 2)
for x, y, f in zip(xs, ys, fit):
    d.line([at(x, y), at(x, f)], RED, 2, dash="4 3")
    d.node(*at(x, y), r=5, fill=INK)
    px, py = at(x, (y + f) / 2)
    d.text(px + (9 if y < f else -9), py, f"{y - f:+.1f}".replace("-", "−"), size=13, color=RED, anchor="start" if y < f else "end")
assert w == 1
d.text(222, 232, f"y = x + {b:g}", size=14, color=BLUE)
d.text(222, 250, "(solid line)", size=12, color=BLUE)

# (b) triangle to scale: legs sqrt(5) and 1, hypotenuse sqrt(6)
s, ox, oy = 105, 430, 240
A, B, C = (ox, oy), (ox + s * expl, oy), (ox + s * expl, oy - s * res)
d.shapes.append(f'<path d="M385 {oy + 32} L425 {oy - 26} L712 {oy - 26} L690 {oy + 32} Z" fill="{PALE["grey"]}"/>')
d.shapes.append(f'<path d="M{A[0]} {A[1]} L{B[0]:.1f} {B[1]}" stroke="{BLUE}" stroke-width="2" fill="none"/>')
d.shapes.append(f'<path d="M{B[0]:.1f} {B[1]} L{C[0]:.1f} {C[1]:.1f}" stroke="{RED}" stroke-width="2" stroke-dasharray="5 3" fill="none"/>')
d.shapes.append(f'<path d="M{A[0]} {A[1]} L{C[0]:.1f} {C[1]:.1f}" stroke="{INK}" stroke-width="2" fill="none"/>')
d.shapes.append(f'<path d="M{B[0] - 11:.1f} {oy} v-11 h11" stroke="{INK}" fill="none"/>')
d._head(*B, 0, BLUE); d._head(*C, -math.pi / 2, RED); d._head(*C, math.atan2(-res, expl), INK)
d.text(385, 51, "(b) the same data as vectors with four components", size=13, anchor="start")
d.text(B[0] - 6, C[1] - 16, "y", size=15, bold=True)
d.text(530, 172, f"length √6 ≈ {total:.2f}", size=13, anchor="end")
d.text(545, oy + 15, f"fit minus mean: √5 ≈ {expl:.2f}", size=13, color=BLUE)
d.text(C[0] - 2, oy + 48, "vertical side: residual, length 1", size=13, color=RED, anchor="end")
d.text(ox - 14, oy, "m", size=15, bold=True)
d.text(385, 312, "m: every component equal to the mean, 3", size=13, anchor="start")
d.text(385, 330, "shaded: column space of X", size=13, anchor="start")
d.save(__file__)
