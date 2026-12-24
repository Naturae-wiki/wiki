"""Concentrations in 2 N2O5 -> 4 NO2 + O2 against time, with the tangents at 500 s and one chord.

The model curve starts at 0.0200 mol/L of N2O5 and halves every 500 s (values chosen for illustration).
Used by content/physical-chemistry/chemical-kinetics/rate-of-reaction.md
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

C0, K, T0 = 20.0, log(2) / 500, 500.0  # mmol/L, 1/s, s
X0, X1, Y0, Y1, TMAX, CMAX = 80, 520, 330, 30, 1500, 40


def px(t, c):
    return X0 + (X1 - X0) * t / TMAX, Y0 + (Y1 - Y0) * c / CMAX


def n2o5(t):
    return C0 * exp(-K * t)


species = [("NO_2", 4, 0, BLUE, "9 5"), ("N_2O_5", -2, C0, RED, None), ("O_2", 1, 0, GREEN, "3 4")]

fig = Svg(660, 390)
for c in range(0, 41, 10):
    x, y = px(0, c)
    fig.line(x - 5, y, x, y)
    fig.text(x - 10, y + 5, str(c), 13, anchor="end")
for t in range(0, 1501, 250):
    x, y = px(t, 0)
    fig.line(x, y, x, y + 5)
    fig.text(x, y + 20, str(t), 13)
fig.line(X0, Y0, X0, Y1)
fig.line(X0, Y0, X1, Y0)
fig.text((X0 + X1) / 2, 374, "time / s")
fig.raw('<text transform="translate(28 180) rotate(-90)" font-size="14" fill="#2b2724" '
        'text-anchor="middle">concentration / (mmol/L)</text>')

v = -(-K * n2o5(T0)) / 2  # rate of reaction at T0
for name, nu, start, color, dash in species:
    def conc(t):
        return start + nu * (C0 - n2o5(t)) / 2
    fig.path([px(20 * i, conc(20 * i)) for i in range(76)], color, 2.4, dash)
    c, half = conc(T0), 210
    fig.line(*px(T0 - half, c - nu * v * half), *px(T0 + half, c + nu * v * half), INK, 1.5)
    fig.circle(*px(T0, c), 4, fill=color, stroke=color)
    x, y = px(TMAX, conc(TMAX))
    fig.text(x + 10, y + 5, name, color=color, anchor="start", weight="bold")
fig.line(*px(0, C0), *px(1000, n2o5(1000)), RED, 1.4, "2 5")
fig.text(*px(440, 21.5), f"slope +{4 * v * 1000:.1f}", 13, anchor="end")
fig.text(*px(445, 7.6), f"slope −{2 * v * 1000:.1f}", 13, anchor="end")
fig.text(*px(560, 3.0), f"slope +{v * 1000:.1f}", 13, anchor="start")
fig.text(*px(790, 9.6), "chord", 13, RED, anchor="start")
fig.text(X1 + 10, 160, "slopes in", 13, anchor="start")
fig.text(X1 + 10, 180, "µmol L^{−1} s^{−1}", 13, anchor="start")
fig.save(__file__)
print(v, [n2o5(t) for t in (0, 400, 500, 600, 1000)], K * C0 / 2)
