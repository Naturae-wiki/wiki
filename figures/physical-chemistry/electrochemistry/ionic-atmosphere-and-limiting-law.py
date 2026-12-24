"""Left: charge of the ionic atmosphere per unit of distance from the central ion for a 1:1 electrolyte in water at
25 °C, at 0.01 and 0.1 mol/L. Right: log10 of the mean activity coefficient of NaCl against the square root of the
ionic strength: limiting law, extended equation with a = 0.40 nm, and the fit to measurements by Partanen and Partanen.

Used by content/physical-chemistry/electrochemistry/debye-huckel-theory.md
"""
import sys
from math import exp, log, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

K1, A = 3.289, 0.51                                    # kappa at I = 1 mol/L in 1/nm; limiting-law constant
fig = Svg(660, 340)
Y, H = 280, 225


def frame(x, w, title, xt, xs, xmax, ys, f):
    fig.text(x + w / 2, 22, title, 15, weight="bold")
    fig.line(x, Y, x + w + 6, Y)
    fig.line(x, Y, x, Y - H - 6)
    for v in ys:
        fig.line(x - 5, f(0, v)[1], x, f(0, v)[1])
        fig.text(x - 8, f(0, v)[1] + 5, f"{v:g}".replace("-", "−"), 13, anchor="end")
    for v in xs:
        fig.line(x + w * v / xmax, Y, x + w * v / xmax, Y + 5)
        fig.text(x + w * v / xmax, Y + 20, f"{v:g}", 13)
    fig.text(x + w / 2, Y + 43, xt, 13)


def p(r, v):
    return 62 + 235 * r / 12, Y - H * v / 0.4


frame(62, 235, "Charge of the atmosphere", "distance from the ion, r / nm", (0, 2, 4, 6, 8, 10, 12), 12, (0, .1, .2, .3, .4), p)
fig.raw(f'<text transform="translate(20 168) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        'fraction of charge per nm</text>')
for c, col, dash in ((0.1, RED, None), (0.01, BLUE, "9 4")):
    k = K1 * sqrt(c)
    fig.path([p(r, k * k * r * exp(-k * r)) for r in (12 * (n / 70) ** 1.5 for n in range(71))], col, 2.6, dash)
    x, y = p(1 / k, k / exp(1))
    fig.line(x, y, x, Y, col, 1.2, "3 3")
fig.text(*p(2.2, 0.33), "0.1 mol/L", 14, RED, "start")
fig.text(*p(2.2, 0.295), "1/κ = 0.96 nm", 13, RED, "start")
fig.text(*p(4.6, 0.172), "0.01 mol/L", 14, BLUE, "start")
fig.text(*p(4.6, 0.138), "1/κ = 3.0 nm", 13, BLUE, "start")


def q(s, v):
    return 408 + 215 * s / 0.4, Y - H * (v + 0.21) / 0.21


frame(408, 215, "Sodium chloride at 25 °C", "√I / (mol/L)^{1/2}", (0, .1, .2, .3, .4), 0.4, (0, -.05, -.1, -.15, -.2), q)
fig.text(338, 170, "log_{10} γ_±", 13)
S = [0.4 * n / 50 for n in range(51)]
fig.path([q(s, -A * s) for s in (0, 0.4)], RED, 2.2, "9 4")
fig.path([q(s, -A * s / (1 + K1 * 0.4 * s)) for s in S], OCHRE, 2.2, "2 4")
fig.path([q(s, (-1.1744 * s / (1 + 1.4 * s) + 0.0716 * s * s) / log(10)) for s in S], BLUE, 2.6)
fig.text(*q(0.17, -0.142), "limiting law", 14, RED, "end")
fig.text(*q(0.27, -0.074), "measured", 14, BLUE, "start")
fig.text(*q(0.312, -0.148), "extended", 14, OCHRE, "start")
fig.save(__file__)
