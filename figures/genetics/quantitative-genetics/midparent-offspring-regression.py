"""Offspring value against midparent value for two heritabilities, 0.2 and 0.8.

Simulated families (fixed seed): additive values and environmental deviations are normal, phenotypic
standard deviation 10 cm, population mean 100 cm. The line drawn has slope h^2 through the mean.
Used by content/genetics/quantitative-genetics/heritability.md
"""
import sys
from math import sqrt
from pathlib import Path
from random import Random

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

MEAN, SD, N, LO, HI, SIZE = 100, 10, 110, 70, 130, 240


def families(h2, rng):
    sa, se = SD * sqrt(h2), SD * sqrt(1 - h2)
    for _ in range(N):
        a1, a2 = rng.gauss(0, sa), rng.gauss(0, sa)
        mid = MEAN + (a1 + a2 + rng.gauss(0, se) + rng.gauss(0, se)) / 2
        yield mid, MEAN + (a1 + a2) / 2 + rng.gauss(0, sa / sqrt(2)) + rng.gauss(0, se)


fig = Svg(660, 350)
rng = Random(4)
for left, h2, color in ((70, 0.2, BLUE), (395, 0.8, RED)):
    X = lambda v: left + (v - LO) / (HI - LO) * SIZE
    Y = lambda v: 285 - (v - LO) / (HI - LO) * SIZE
    fig.line(left, 285, left + SIZE, 285)
    fig.line(left, 285, left, 45)
    for t in range(LO, HI + 1, 20):
        fig.line(X(t), 285, X(t), 290)
        fig.text(X(t), 306, str(t), 13)
        fig.line(left - 5, Y(t), left, Y(t))
        fig.text(left - 9, Y(t) + 4.5, str(t), 13, anchor="end")
    dots = "".join(f"M{X(m):.0f},{Y(o):.0f}h0" for m, o in families(h2, rng) if LO < o < HI)
    fig.raw(f'<path d="{dots}" stroke="{color}" stroke-width="5" stroke-linecap="round" opacity="0.6"/>')
    fig.line(X(75), Y(MEAN - 25 * h2), X(125), Y(MEAN + 25 * h2), INK, 2.4)
    fig.text(left + SIZE / 2, 28, f"h^2 = {h2}: slope {h2}", 15, weight="bold")
    fig.text(left + SIZE / 2, 332, "midparent height (cm)", 14)
fig.raw('<text transform="translate(20,165) rotate(-90)" font-size="14" fill="#2b2724" '
        'text-anchor="middle">offspring height (cm)</text>')
fig.save(__file__)
