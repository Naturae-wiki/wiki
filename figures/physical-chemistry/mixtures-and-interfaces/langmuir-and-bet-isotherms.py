"""Left: Langmuir isotherms at three temperatures (K = 2.0 at 300 K, enthalpy of adsorption -40 kJ/mol).
Right: BET isotherms for c = 110 and c = 2, with the Langmuir curve of the same initial slope as c = 110.

Used by content/physical-chemistry/mixtures-and-interfaces/adsorption-isotherms.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

R = 8.314462618
Y0, Y1 = 335, 50


def axes(fig, x0, x1, xr, xt, yr, yt, xlab, title):
    def px(x, y):
        return x0 + (x1 - x0) * (x - xr[0]) / (xr[1] - xr[0]), Y0 + (Y1 - Y0) * (y - yr[0]) / (yr[1] - yr[0])
    fig.line(x0, Y0, x0, Y1)
    fig.line(x0, Y0, x1, Y0)
    for x in xt:
        a = px(x, 0)[0]
        fig.line(a, Y0, a, Y0 + 5)
        fig.text(a, Y0 + 20, f"{x:g}", 13)
    for y in yt:
        b = px(0, y)[1]
        fig.line(x0 - 5, b, x0, b)
        fig.text(x0 - 9, b + 5, f"{y:g}", 13, anchor="end")
    fig.text((x0 + x1) / 2, 377, xlab)
    fig.text((x0 + x1) / 2, 24, title, weight="bold")
    return px


fig = Svg(660, 392)
P = axes(fig, 45, 315, (0, 5), range(6), (0, 1.1), (0, 0.25, 0.5, 0.75, 1), "pressure / bar", "Langmuir: fraction of sites covered")
fig.line(*P(0, 1), *P(5, 1), INK, 1.1, "2 4")
for T, color, dash, ly in ((280, BLUE, None, 0.93), (300, GREEN, "2 4", 0.76), (350, RED, "9 4", 0.33)):
    K = 2.0 * exp(40000 / R * (1 / T - 1 / 300))
    fig.path([P(p, K * p / (1 + K * p)) for p in [5 * (i / 60) ** 1.7 for i in range(61)]], color, 2.3, dash)
    fig.text(*P(0.95 if T == 280 else 3.6, ly), f"{T} K", 13, color, weight="bold")

Q = axes(fig, 382, 645, (0, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 5), range(6), "relative pressure x = p / p*",
         "BET: amount / monolayer amount")
bet = lambda x, c: c * x / ((1 - x) * (1 + (c - 1) * x))
fig.rect(*Q(0.05, 5), Q(0.3, 0)[0] - Q(0.05, 0)[0], Y0 - Y1, fill="#ece4d4", stroke="none")
fig.line(*Q(0, 1), *Q(1, 1), INK, 1.1, "2 4")
grid = [0.8 * (i / 70) ** 1.8 for i in range(71)]
fig.path([Q(x, bet(x, 110)) for x in grid], BLUE, 2.4)
fig.path([Q(x, bet(x, 2)) for x in grid], RED, 2.2, "9 4")
fig.path([Q(x, 110 * x / (1 + 110 * x)) for x in [(i / 60) ** 2.5 for i in range(61)]], GREEN, 2.2, "2 4")
fig.text(*Q(0.68, 3.95), "BET, c = 110", 13, BLUE, "end", "bold")
fig.text(*Q(0.66, 1.9), "c = 2", 13, RED, "start", "bold")
fig.text(*Q(0.78, 0.65), "Langmuir", 13, GREEN, weight="bold")
fig.text(*Q(0.175, 4.7), "BET plot", 13)
fig.save(__file__)
