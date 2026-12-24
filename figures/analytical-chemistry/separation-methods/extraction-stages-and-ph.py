"""Left: fraction of a solute left in water after sharing one total volume of solvent among n portions
(D = 5, total solvent volume equal to the water volume). Right: distribution ratio of a weak acid and of
a weak base against pH (K_D = 80, pKa 4.2 for the acid; K_D = 80, pKa 9.2 of the conjugate acid for the base).
Used by analytical-chemistry/separation-methods/liquid-liquid-extraction.
"""
import sys
from math import exp, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 330)
D = 5
# left panel: bars
x0, y0, h = 62, 270, 210
Y = lambda pc: y0 - h * pc / 20
fig.text(180, 24, "One solvent volume, n portions", weight="bold")
fig.line(x0, y0, 310, y0)
fig.line(x0, y0, x0, Y(20))
for t in (0, 5, 10, 15, 20):
    fig.line(x0 - 4, Y(t), x0, Y(t))
    fig.text(x0 - 8, Y(t) + 5, str(t), 13, anchor="end")
fig.raw('<text transform="translate(20,165) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">left in the water / %</text>')
for k, n in enumerate((1, 2, 3, 4, 5)):
    q = 100 / (1 + D / n) ** n
    x = x0 + 14 + 47 * k
    fig.rect(x, Y(q), 32, y0 - Y(q), fill="#c9d6df", stroke=BLUE)
    fig.text(x + 16, Y(q) - 6, f"{q:.1f}", 13)
    fig.text(x + 16, y0 + 18, str(n), 13)
lim = 100 * exp(-D)
fig.line(x0, Y(lim), 310, Y(lim), RED, 1.6, "5 4")
fig.text(306, Y(12.5), f"dashed: limit {lim:.2f} %", 13, RED, "end")
fig.text(186, y0 + 40, "number of portions n", 13)
# right panel: log D against pH
X = lambda ph: 400 + 230 * ph / 14
Z = lambda l: 60 + 210 * (3 - l) / 7
fig.text(515, 24, "Distribution ratio and pH", weight="bold")
fig.line(X(0), Z(-4), X(14), Z(-4))
fig.line(X(0), Z(-4), X(0), Z(3))
for ph in range(0, 15, 2):
    fig.line(X(ph), Z(-4), X(ph), Z(-4) + 4)
    fig.text(X(ph), Z(-4) + 18, str(ph), 13)
for l in range(-4, 4):
    fig.line(X(0) - 4, Z(l), X(0), Z(l))
    fig.text(X(0) - 8, Z(l) + 5, str(l).replace("-", "−"), 13, anchor="end")
fig.raw('<text transform="translate(362,165) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">log D</text>')
fig.text(515, y0 + 40, "pH of the water phase", 13)
acid = lambda ph: log10(80 / (1 + 10 ** (ph - 4.2)))
base = lambda ph: log10(80 / (1 + 10 ** (9.2 - ph)))
for f, c, d in ((acid, RED, None), (base, BLUE, "7 4")):
    pts = [(X(i * 0.175), Z(f(i * 0.175))) for i in range(81)]
    fig.path([p for p in pts if p[1] <= Z(-4)], c, 2, d)
fig.text(X(1.2), Z(2.2), "acid", 14, RED)
fig.text(X(12.8), Z(2.2), "base", 14, BLUE)
fig.save(__file__)
