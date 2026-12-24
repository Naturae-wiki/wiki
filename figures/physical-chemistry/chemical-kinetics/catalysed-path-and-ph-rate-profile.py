"""Left: Gibbs energy profiles of a reaction without a catalyst and with one (two steps).
Right: log k against pH for a reaction catalysed by H3O+ and OH-, with
k = k0 + kH[H+] + kOH Kw/[H+], k0 = 1e-8 1/s, kH = 1e-3 and kOH = 1 L/(mol s).

Used by content/physical-chemistry/chemical-kinetics/catalysis.md
"""
import sys
from math import cos, log10, pi
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 345)

# left: profiles through given (coordinate, Gibbs energy in kJ/mol) extremes, joined by cosine arcs
X, W = 52, 258


def p(s, g):
    return X + W * s, 238 - 1.65 * g


def profile(knots, n=14):
    out = []
    for (s0, g0), (s1, g1) in zip(knots, knots[1:]):
        out += [p(s0 + (s1 - s0) * k / n, g0 + (g1 - g0) * (1 - cos(pi * k / n)) / 2) for k in range(n)]
    return out + [p(*knots[-1])]


fig.text(X + W / 2, 20, "Same ends, different path", 15, weight="bold")
fig.arrow(X, 290, X, 45)
fig.arrow(X, 290, X + W + 14, 290)
for g in (0, 50, 100):
    fig.line(X - 5, p(0, g)[1], X, p(0, g)[1])
    fig.text(X - 8, p(0, g)[1] + 5, str(g), 13, anchor="end")
fig.path(profile([(0, 0), (0.14, 0), (0.5, 100), (0.86, -20), (1, -20)]), INK, 2.2, "8 4")
fig.path(profile([(0, 0), (0.1, 0), (0.31, 65), (0.47, 30), (0.66, 75), (0.88, -20), (1, -20)]), RED, 2.6)
fig.text(*p(0.5, 105), "uncatalysed, 100", 13, INK)
fig.text(*p(0.74, 74), "catalysed, 75", 13, RED, "start")
fig.text(*p(0.47, 14), "intermediate", 13, RED)
fig.text(*p(0.01, -13), "reactants", 13, INK, "start")
fig.text(*p(0.91, -14), "products", 13, INK, "start")
fig.text(X + W / 2, 312, "reaction coordinate", 13)
fig.raw(f'<text transform="translate(14 165) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        'standard Gibbs energy / (kJ/mol)</text>')

# right
X2, Y0, W2, H = 412, 290, 225, 235
k0, kh, koh, kw = 1e-8, 1e-3, 1.0, 1e-14


def q(ph, y):
    return X2 + W2 * ph / 12, Y0 - H * (y + 9) / 7


fig.text(X2 + W2 / 2, 20, "Acid, base and no catalysis", 15, weight="bold")
fig.line(X2, Y0, X2 + W2 + 8, Y0)
fig.line(X2, Y0, X2, Y0 - H - 8)
for ph in range(0, 13, 2):
    fig.line(q(ph, 0)[0], Y0, q(ph, 0)[0], Y0 + 5)
    fig.text(q(ph, 0)[0], Y0 + 20, str(ph), 13)
for y in range(-9, -1):
    fig.line(X2 - 5, q(0, y)[1], X2, q(0, y)[1])
    fig.text(X2 - 8, q(0, y)[1] + 5, f"−{-y}", 13, anchor="end")
fig.line(*q(0, -3), *q(6, -9), OCHRE, 1.4, "5 4")
fig.line(*q(5, -9), *q(12, -2), GREEN, 1.4, "5 4")
fig.line(*q(0, -8), *q(12, -8), INK, 1.2, "2 4")
fig.path([q(ph / 5, log10(k0 + kh * 10 ** (-ph / 5) + koh * kw * 10 ** (ph / 5))) for ph in range(61)], BLUE, 2.6)
fig.text(*q(1.9, -4.1), "k_H[H_3O^+]", 13, OCHRE, "start")
fig.text(*q(8.4, -4.3), "k_{OH}[OH^−]", 13, GREEN, "end")
fig.text(*q(11.9, -7.8), "k_0", 13, INK, "end")
fig.text(X2 + W2 / 2, Y0 + 42, "pH", 13)
fig.raw(f'<text transform="translate({X2 - 34} {Y0 - H / 2:.0f}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">log(k / s⁻¹)</text>')
fig.save(__file__)
