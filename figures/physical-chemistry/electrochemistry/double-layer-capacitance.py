"""Differential capacitance of the double layer against the potential from the potential of zero charge, for a 1:1
electrolyte in water at 25 °C: Stern with a compact layer of 0.20 F/m2 (solid) and Gouy-Chapman at 0.01 mol/L (dashed).

Used by content/physical-chemistry/electrochemistry/electrical-double-layer.md
"""
import sys
from math import cosh, sinh, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

VT, CH = 0.0256926, 0.20
fig = Svg(660, 320)
X, Y, W, H = 90, 262, 420, 225


def p(v, c):
    return X + W * (v + 0.3) / 0.6, Y - H * c / 0.3


fig.line(X, Y, X + W + 6, Y)
fig.line(X, Y, X, Y - H - 6)
for c in (0, .05, .1, .15, .2, .25, .3):
    fig.line(X - 5, p(0, c)[1], X, p(0, c)[1])
    fig.text(X - 8, p(0, c)[1] + 5, f"{c:g}", 13, anchor="end")
for v in (-300, -200, -100, 0, 100, 200, 300):
    fig.line(p(v / 1e3, 0)[0], Y, p(v / 1e3, 0)[0], Y + 5)
    fig.text(p(v / 1e3, 0)[0], Y + 20, str(v).replace("-", "−"), 13)
fig.text(X + W / 2, Y + 44, "potential of the electrode relative to zero charge / mV", 13)
fig.raw(f'<text transform="translate(38 150) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        'capacitance / (F/m²)</text>')
fig.line(X, p(0, CH)[1], X + W, p(0, CH)[1], "#9b9488", 1.2, "3 4")
fig.text(X + W + 10, p(0, CH)[1] + 5, "compact layer alone", 13, INK, "start")
for conc, col, dy in ((0.1, BLUE, .006), (0.01, RED, -.021), (0.001, OCHRE, -.021)):
    cd0, pre = 0.722062 * sqrt(conc / 0.1), 0.117331 * sqrt(conc)
    st, g = [], []
    for n in range(-60, 61):
        d = 0.2 * n / 60
        cd, tot = cd0 * cosh(d / (2 * VT)), d + pre * sinh(d / (2 * VT)) / CH
        if abs(tot) <= 0.3:
            st.append(p(tot, 1 / (1 / cd + 1 / CH)))
        if cd <= 0.3:
            g.append(p(d, cd))
    fig.path(st, col, 2.6)
    if conc == 0.01:
        fig.path(g, col, 1.8, "5 4")
        fig.text(*p(0.045, 0.262), "0.01 mol/L, Gouy-Chapman", 13, col, "start")
    fig.text(X + W / 2, p(0, 1 / (1 / cd0 + 1 / CH) + dy)[1], f"{conc:g} mol/L", 13, col)
fig.save(__file__)
