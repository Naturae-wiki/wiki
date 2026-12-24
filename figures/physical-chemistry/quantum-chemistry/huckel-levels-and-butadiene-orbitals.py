"""Left: Hueckel pi levels of ethene, butadiene and benzene on one energy scale, with their electrons.
Right: the four pi orbitals of butadiene; circle areas are the squared coefficients, filled = +, open = -.
All numbers come from c_j = sqrt(2/(n+1)) sin(j k pi/(n+1)) and E = alpha + 2 beta cos(...).
Used by content/physical-chemistry/quantum-chemistry/huckel-method.md"""
import sys
from math import cos, pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 400)
Y = lambda e: 205 + 72 * e  # e in units of beta: lower energy (larger e) is lower on the page
fig.arrow(48, 378, 48, 42)
fig.text(20, 32, "energy", 13, anchor="start")
for e, s in ((-2, "α − 2β"), (-1, "α − β"), (0, "α"), (1, "α + β"), (2, "α + 2β")):
    fig.line(44, Y(e), 52, Y(e))
    fig.text(58, Y(e) + 5, s, 13, anchor="start")
fig.line(108, Y(0), 350, Y(0), INK, 1.1, "4 4")


def level(x, e, n, w=30):
    fig.line(x - w / 2, Y(e), x + w / 2, Y(e), BLUE if e > 0 else RED, 2.6, None if e > 0 else "6 5")
    if n:
        fig.arrow(x - 6, Y(e) + 12, x - 6, Y(e) - 13, INK, 1.4)
        fig.arrow(x + 6, Y(e) - 13, x + 6, Y(e) + 12, INK, 1.4)


chain = lambda n, k: 2 * cos(k * pi / (n + 1))
for x, n, name in ((140, 2, "ethene"), (222, 4, "butadiene")):
    fig.text(x, 24, name, 14, weight="bold")
    for k in range(1, n + 1):
        level(x, chain(n, k), k <= n // 2)
fig.text(312, 24, "benzene", 14, weight="bold")
for k, dx in ((0, 0), (1, -19), (-1, 19), (2, -19), (-2, 19), (3, 0)):
    e = 2 * cos(2 * pi * k / 6)
    level(312 + dx, e, e > 0)

fig.line(364, 40, 364, 380, INK, 1)
fig.text(512, 24, "orbitals of butadiene", 14, weight="bold")
for k in range(1, 5):
    e = chain(4, k)
    y = {1: 340, 2: 253, 3: 166, 4: 79}[k]
    fig.text(376, y + 5, f"ψ_{k}", 15, anchor="start")
    xs = [428 + 46 * j for j in range(4)]
    fig.line(xs[0], y, xs[3], y, INK, 1.6)
    c = [sqrt(2 / 5) * sin(j * k * pi / 5) for j in range(1, 5)]
    for x, v in zip(xs, c):
        fig.circle(x, y, 30 * abs(v), BLUE if v > 0 else "#fbf8f2", BLUE, 1.8)
    for j in range(3):
        if c[j] * c[j + 1] < 0:
            m = (xs[j] + xs[j + 1]) / 2
            fig.line(m, y - 27, m, y + 27, RED, 1.6, "4 4")
    fig.text(652, y - 2, f"{'+' if e > 0 else '−'}{abs(e):.3f} β", 13, anchor="end")
    fig.text(652, y + 15, "filled" if k < 3 else "empty", 13, anchor="end")
fig.text(497, 392, "filled circle: +   open circle: −", 13)
fig.save(__file__)
