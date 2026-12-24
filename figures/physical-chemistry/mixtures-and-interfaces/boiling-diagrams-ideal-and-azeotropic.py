"""Boiling-point diagrams at 1 atm. Left: benzene-toluene, ideal, with the tie line at 95 °C and the steps of
fractional distillation. Right: ethanol-water, van Laar activity coefficients with the minimum-boiling azeotrope.

Vapour pressures from Antoine equations; van Laar constants 1.68 and 0.952, the second adjusted so that the
azeotrope falls at the measured ethanol mole fraction 0.895.
Used by content/physical-chemistry/mixtures-and-interfaces/liquid-vapour-diagrams-and-distillation.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

ATM = 760  # mmHg
Y0, Y1 = 335, 50


def antoine(a, b, c):
    return lambda t: 10 ** (a - b / (t + c)) / ATM


BZ, TOL = antoine(6.90565, 1211.033, 220.79), antoine(6.95464, 1344.8, 219.482)
ET, WA = antoine(8.20417, 1642.89, 230.3), antoine(8.07131, 1730.63, 233.426)


def gammas(x, a=1.68, b=0.952):
    w, d = 1 - x, a * x + b * (1 - x)
    return exp(a * (b * w / d) ** 2), exp(b * (a * x / d) ** 2)


def bubble(x, p1, p2, g=lambda x: (1, 1)):
    """Boiling temperature at 1 atm and vapour mole fraction of component 1."""
    g1, g2 = g(x)
    lo, hi = 40, 130
    for _ in range(60):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if x * g1 * p1(t) + (1 - x) * g2 * p2(t) < 1 else (lo, t)
    return t, x * g1 * p1(t)


def axes(fig, x0, x1, yr, yt, xlab, title):
    def px(x, y):
        return x0 + (x1 - x0) * x, Y0 + (Y1 - Y0) * (y - yr[0]) / (yr[1] - yr[0])
    fig.rect(x0, Y1, x1 - x0, Y0 - Y1, width=1.4)
    for x in (0, 0.2, 0.4, 0.6, 0.8, 1):
        a = px(x, yr[0])[0]
        fig.line(a, Y0, a, Y0 + 5)
        fig.text(a, Y0 + 20, f"{x:g}", 13)
    for y in yt:
        b = px(0, y)[1]
        fig.line(x0 - 5, b, x0, b)
        fig.text(x0 - 9, b + 5, str(y), 13, anchor="end")
    fig.text((x0 + x1) / 2, 377, xlab)
    fig.text((x0 + x1) / 2, 24, title, weight="bold")
    return px


fig = Svg(660, 392)
grid = [i / 60 for i in range(61)]
L = axes(fig, 45, 315, (78, 114), range(80, 111, 10), "mole fraction of benzene", "Benzene–toluene, T / °C")
pts = [(x, *bubble(x, BZ, TOL)) for x in grid]
fig.path([L(x, t) for x, t, _ in pts], BLUE, 2.3)
fig.path([L(y, t) for _, t, y in pts], RED, 2.3, "8 4")
x = 0.5
for _ in range(3):
    t, y = bubble(x, BZ, TOL)
    fig.line(*L(x, t), *L(y, t), GREEN, 1.6)
    t2 = bubble(y, BZ, TOL)[0]
    fig.line(*L(y, t), *L(y, t2), GREEN, 1.6)
    x = y
xl, yv = 0.4045, 0.6263
fig.line(*L(xl, 95), *L(yv, 95), INK, 1.6)
for q, r in ((xl, 4), (0.5, 4), (yv, 4)):
    fig.circle(*L(q, 95), r, fill=INK)
fig.text(*L(xl - 0.025, 94.6), "L", 13, anchor="end")
fig.text(*L(yv + 0.025, 95), "V", 13, anchor="start")
fig.text(*L(0.5, 96), "M", 13)
fig.text(*L(0.23, 83.5), "liquid", 14, BLUE, weight="bold")
fig.text(*L(0.72, 106.5), "vapour", 14, RED, weight="bold")

P = axes(fig, 375, 645, (76, 102), range(80, 101, 5), "mole fraction of ethanol", "Ethanol–water, T / °C")
pts = [(x, *bubble(x, ET, WA, gammas)) for x in [0, .004, .008, .012, .017, .023, .03, .04, .05, .07, .09, .12]
       + [0.16 + 0.03 * i for i in range(29)]]
fig.path([P(x, t) for x, t, _ in pts], BLUE, 2.3)
fig.path([P(y, t) for _, t, y in pts], RED, 2.3, "8 4")
za = P(0.895, bubble(0.895, ET, WA, gammas)[0])
print("azeotrope", bubble(0.895, ET, WA, gammas))
fig.circle(*za, 5, fill=INK)
fig.arrow(za[0] - 25, za[1] - 78, za[0] - 3, za[1] - 9)
fig.text(za[0] - 30, za[1] - 100, "azeotrope", 13)
fig.text(za[0] - 30, za[1] - 84, "x = y = 0.895", 13)
fig.text(*P(0.13, 78.5), "liquid", 14, BLUE, weight="bold")
fig.text(*P(0.65, 95), "vapour", 14, RED, weight="bold")
fig.save(__file__)
