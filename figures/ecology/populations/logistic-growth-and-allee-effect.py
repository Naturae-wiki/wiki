"""Logistic growth in time, and the growth rate against population size with harvest and Allee effect.

Left: solutions of dN/dt = rN(1 - N/K) from 0.05K and 1.5K, with the exponential for comparison.
Right: logistic parabola, a constant harvest H = 0.21 rK (steady states 0.3K and 0.7K), and
strong Allee growth sN(1 - N/K)(N/A - 1) with A = 0.2K and s = 0.3r.
Used by content/ecology/populations/logistic-population-growth.md
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE, PAPER

fig = Svg(660, 370, font=13)
GREY = "#d8d0c0"


def logistic(n0, t):
    return 1 / (1 + (1 - n0) / n0 * exp(-t))


# left panel: x = N/K against rt
X = lambda t: 50 + t * 26
Y = lambda n: 300 - n * 150
fig.text(155, 28, "Size against time", 14, weight="bold")
fig.line(X(0), 60, X(0), Y(0))
fig.line(X(0), Y(0), X(9), Y(0))
fig.line(X(0), Y(1), X(9), Y(1), INK, 1.2, "5 4")
fig.line(X(0), Y(0.5), X(log(19)), Y(0.5), GREY, 1.2, "3 3")
fig.line(X(log(19)), Y(0.5), X(log(19)), Y(0), GREY, 1.2, "3 3")
for n, s in ((0, "0"), (0.5, "K/2"), (1, "K")):
    fig.text(X(0) - 7, Y(n) + 4.5, s, anchor="end")
for t in (0, 2, 4, 6, 8):
    fig.text(X(t), Y(0) + 19, str(t))
fig.text(X(4.5), Y(0) + 42, "time, in units of 1/r")
pts = [i / 70 * 9 for i in range(71)]
fig.path([(X(t), Y(logistic(0.05, t))) for t in pts], BLUE, 2.5)
fig.path([(X(t), Y(logistic(1.5, t))) for t in pts], GREEN, 2.2, "2 4")
end = log(1.55 / 0.05)
fig.path([(X(end * i / 60), Y(0.05 * exp(end * i / 60))) for i in range(61)], RED, 2.2, "8 4")
fig.circle(X(log(19)), Y(0.5), 4, BLUE, BLUE)
fig.text(X(3.75), Y(1.4), "exponential", color=RED, anchor="start")
fig.text(X(4.6), Y(0.62), "logistic,", color=BLUE, anchor="start")
fig.text(X(4.6), Y(0.62) + 17, "start 0.05K", color=BLUE, anchor="start")
fig.text(X(0.75), Y(1.33), "start 1.5K", color=GREEN, anchor="start")

# right panel: growth rate in units of rK against N/K
X2 = lambda n: 385 + n * 230
Y2 = lambda g: 250 - g * 700
fig.text(X2(0.5), 28, "Growth rate against size", 14, weight="bold")
fig.line(X2(0), 60, X2(0), Y2(-0.07))
fig.line(X2(0), Y2(0), X2(1.08), Y2(0))
for g, s in ((0, "0"), (0.25, "rK/4")):
    fig.text(X2(0) - 7, Y2(g) + 4.5, s, anchor="end")
fig.line(X2(0) - 4, Y2(0.25), X2(0), Y2(0.25))
ns = [i / 70 * 1.04 for i in range(71)]
allee = lambda n: 0.3 * n * (1 - n) * (n / 0.2 - 1)
fig.path([(X2(n), Y2(n * (1 - n))) for n in ns], BLUE, 2.5)
fig.path([(X2(n), Y2(allee(n))) for n in ns], RED, 2.2, "8 4")
fig.line(X2(0), Y2(0.21), X2(1.04), Y2(0.21), OCHRE, 2, "2 4")
fig.text(X2(1.04), Y2(0.21) - 7, "harvest H", color=OCHRE, anchor="end")
fig.text(X2(0.5), Y2(0.25) - 9, "logistic", color=BLUE)
fig.text(X2(0.47), Y2(0.045), "Allee", color=RED, anchor="start")
for n, g, stable in ((0.3, 0.21, 0), (0.7, 0.21, 1), (0.2, 0, 0), (1, 0, 1)):
    fig.circle(X2(n), Y2(g), 4.5, INK if stable else PAPER, INK, 1.8)
fig.text(X2(0.2), Y2(0) + 26, "A")
fig.text(X2(0.5), Y2(0) + 26, "K/2")
fig.line(X2(0.5), Y2(0), X2(0.5), Y2(0) + 5)
fig.text(X2(0.95), Y2(0) + 26, "K")
fig.text(X2(0.5), 342, "population size N")
fig.save(__file__)
