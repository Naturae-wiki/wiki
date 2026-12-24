"""Left: Butler-Volmer current density with its anodic and cathodic parts, one-electron reaction, transfer
coefficient 0.5, exchange current density 10 A/m2, 25 °C. Right: log10 of the cathodic current density for hydrogen
evolution on Pt, Ni and Pb, from exchange current densities in 1 mol/kg sulfuric acid and the same coefficient.

Used by content/physical-chemistry/electrochemistry/electrode-kinetics.md
"""
import sys
from math import exp, log10, sinh
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

f = 96485.33212 / (8.314462618 * 298.15)                   # F/RT, 1/V
fig = Svg(660, 350)
X, W, YM = 62, 236, 165


def p(e, j):
    return X + W * (e + 0.1) / 0.2, YM - 112 * j / 60


fig.text(X + W / 2, 22, "Two opposed currents", 15, weight="bold")
fig.line(X, 48, X, 282)
fig.line(X, 282, X + W + 6, 282)
fig.line(X, YM, X + W, YM, "#9b9488", 1)
fig.line(p(0, 0)[0], 48, p(0, 0)[0], 282, "#9b9488", 1)
for j in (-60, -40, -20, 0, 20, 40, 60):
    fig.line(X - 5, p(0, j)[1], X, p(0, j)[1])
    fig.text(X - 8, p(0, j)[1] + 5, str(j).replace("-", "−"), 13, anchor="end")
for e in (-100, -50, 0, 50, 100):
    fig.line(p(e / 1e3, 0)[0], 282, p(e / 1e3, 0)[0], 287)
    fig.text(p(e / 1e3, 0)[0], 302, str(e).replace("-", "−"), 13)
fig.text(X + W / 2, 326, "overpotential η / mV", 13)
fig.raw(f'<text transform="translate(18 165) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        'current density / (A/m²)</text>')
es = [-0.1 + 0.2 * n / 80 for n in range(81)]
fig.path([p(e, 10 * exp(f * e / 2)) for e in es if 10 * exp(f * e / 2) < 62], RED, 1.8, "8 4")
fig.path([p(e, -10 * exp(-f * e / 2)) for e in es if 10 * exp(-f * e / 2) < 62], BLUE, 1.8, "2 4")
fig.path([p(e, 20 * sinh(f * e / 2)) for e in es if abs(20 * sinh(f * e / 2)) < 62], INK, 2.8)
fig.text(*p(-0.096, 14), "anodic part", 13, RED, "start")
fig.text(*p(0.096, -20), "cathodic part", 13, BLUE, "end")
fig.text(*p(-0.062, -47), "net current", 13, INK, "start")

X2, W2, Y, H = 392, 250, 282, 234


def q(e, l):                                               # e = -eta
    return X2 + W2 * e / 1.2, Y - H * (l + 9) / 13


fig.text(X2 + W2 / 2, 22, "Hydrogen evolution, α = 0.5", 15, weight="bold")
fig.line(X2, Y, X2 + W2 + 6, Y)
fig.line(X2, Y, X2, Y - H - 4)
for l in range(-8, 5, 2):
    fig.line(X2 - 5, q(0, l)[1], X2, q(0, l)[1])
    fig.text(X2 - 8, q(0, l)[1] + 5, str(l).replace("-", "−"), 13, anchor="end")
for e in (0, .2, .4, .6, .8, 1, 1.2):
    fig.line(q(e, 0)[0], Y, q(e, 0)[0], Y + 5)
    fig.text(q(e, 0)[0], Y + 20, "0" if e == 0 else f"−{e:.1f}", 13)
fig.text(X2 + W2 / 2, 326, "overpotential η / V", 13)
fig.raw(f'<text transform="translate(352 165) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        'log_{10} of |j| / (A/m²)</text>'.replace("_{10}", "₁₀"))
fig.line(*q(0, 2), *q(1.2, 2), "#9b9488", 1.2, "3 4")
fig.text(*q(1.2, 2.25), "100 A/m²", 13, anchor="end")
for name, l0, col, dash in (("Pt", 0.9, BLUE, None), ("Ni", -1.2, RED, "9 4"), ("Pb", -8.0, OCHRE, "2 4")):
    j0, pts = 10 ** l0, []
    for n in range(81):
        e = 0.004 + 1.196 * (n / 80) ** 1.7
        l = log10(2 * j0 * sinh(f * e / 2))
        if -9 <= l <= 4:
            pts.append(q(e, l))
    fig.path(pts, col, 2.6, dash)
    fig.line(*q(0, l0), *q(0.1, l0 + 0.1 * f / 2 / 2.302585), col, 1.2)
    fig.circle(*q(0, l0), 3.5, fill=col, stroke=col)
fig.text(*q(0.06, 3.0), "Pt", 14, BLUE)
fig.text(*q(0.38, 0.9), "Ni", 14, RED)
fig.text(*q(0.68, -3.4), "Pb", 14, OCHRE)
fig.save(__file__)
