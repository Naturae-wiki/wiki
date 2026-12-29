"""Egg surface of a sea urchin before, seconds after and about a minute after sperm fusion, and the computed
fraction of eggs fused with exactly one sperm against the rate of fusion, with and without a fast block.
Model: Poisson fusions at rate lam during T = 600 s; the egg closes a time tau after the first one:
P1 = (1 - exp(-lam T)) exp(-lam tau). Used by developmental-biology/early-development/fertilisation.
"""
import sys
from math import exp, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 480, font=13)


def sperm(x, y, c=INK):
    fig.raw(f'<ellipse cx="{x}" cy="{y}" rx="4.5" ry="8" fill="{c}"/>')
    fig.path([(x + 3 * (-1) ** k * (k > 0), y - 8 - 5 * k) for k in range(6)], color=c, width=1.4)


M = 132  # height of the plasma membrane
for x, title in ((20, "Before"), (235, "Seconds after fusion"), (450, "About a minute after")):
    fig.text(x + 95, 20, title, weight="bold", size=14)
    fig.rect(x, M, 190, 62, fill="#f3e6cf", stroke="none")
    fig.line(x, M, x + 190, M, BLUE, 3)
# before
fig.line(20, M - 8, 210, M - 8, GREEN, 2, "7 3")
sperm(75, 90)
sperm(150, 74)
# seconds
fig.line(235, M - 8, 425, M - 8, GREEN, 2, "7 3")
sperm(290, 131, RED)
sperm(380, 88)
for x in (330, 365, 400):
    fig.text(x, M + 58, "+", size=16, weight="bold", color=RED)
fig.text(262, M + 58, "Ca^{2+}", color=RED)
fig.arrow(284, M + 53, 316, M + 53, RED)
for x0 in (20, 235):
    for k in range(6):
        fig.circle(x0 + 20 + 30 * k, M + 14, 7, fill=OCHRE, width=1)
# minute
fig.line(450, 88, 640, 88, GREEN, 4)
sperm(500, 73)
sperm(590, 73)
for k in range(12):
    fig.circle(462 + 15 * k, 104 + 9 * (k % 2), 2, fill=OCHRE, stroke=OCHRE)
fig.text(545, M + 36, "granules emptied")
# key
fig.line(24, 214, 50, 214, GREEN, 2, "7 3")
fig.text(56, 218, "envelope", anchor="start")
fig.line(170, 214, 196, 214, BLUE, 3)
fig.text(202, 218, "plasma membrane", anchor="start")
fig.circle(352, 214, 7, fill=OCHRE, width=1)
fig.text(365, 218, "cortical granule", anchor="start")
fig.text(500, 218, "+  inside positive", anchor="start")
# graph
X0, X1, Y0, Y1 = 75, 640, 432, 252
def px(l): return X0 + (log10(l) + 4) / 4 * (X1 - X0)
def py(p): return Y0 - p * (Y0 - Y1)
fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1)
for e, s in zip(range(-4, 1), ("0.0001", "0.001", "0.01", "0.1", "1")):
    fig.line(px(10 ** e), Y0, px(10 ** e), Y0 + 5)
    fig.text(px(10 ** e), Y0 + 20, s)
for p in (0, 0.5, 1):
    fig.line(X0 - 5, py(p), X0, py(p))
    fig.text(X0 - 9, py(p) + 5, f"{p:g}", anchor="end")
fig.text(357, 472, "rate of successful fusions while the egg is open, per second")
fig.raw('<text transform="translate(26 342) rotate(-90)" font-size="13" text-anchor="middle" fill="#2b2724">one sperm only</text>')
for tau, c, d in ((1, BLUE, None), (60, RED, "7 4")):
    fig.path([(px(l), py((1 - exp(-600 * l)) * exp(-l * tau))) for l in (10 ** (-4 + 4 * k / 80) for k in range(81))], color=c, width=2.4, dash=d)
fig.text(440, 306, "closed after 1 s", color=BLUE, anchor="start")
fig.text(262, 385, "closed after 60 s", color=RED, anchor="start")
fig.text(85, 290, "too few sperm:", anchor="start")
fig.text(85, 307, "many eggs unfertilised", anchor="start")
fig.text(490, 395, "too many:", anchor="start")
fig.text(490, 412, "polyspermy", anchor="start")
fig.save(__file__)
