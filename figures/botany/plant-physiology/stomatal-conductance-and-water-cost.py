"""Pore width, stomatal conductance, and the unequal effect of conductance on water loss and carbon gain.

Left: diffusive conductance to water vapour of 150 pores per mm^2 (slit 14 um long, 10 um deep, two end
corrections), alone and in series with a boundary layer. Right: transpiration and CO2 uptake against
stomatal conductance in a linear uptake model. Used by content/botany/plant-physiology/stomata.md.
"""
import sys
from math import pi, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

def g_pore(w):
    a = pi / 4 * 14e-6 * w * 1e-6
    return 150e6 * a * 2.5e-5 / (10e-6 + pi / 4 * sqrt(4 * a / pi)) / 0.0245

fig = Svg(660, 330, font=13)
def axes(x0, xl, yl, xt, yt, xm, ym, title):
    X = lambda v: x0 + 240 * v / xm
    Y = lambda v: 270 - 205 * v / ym
    fig.line(x0, 270, x0 + 240, 270); fig.line(x0, 270, x0, 60)
    for v in xt:
        fig.line(X(v), 270, X(v), 275); fig.text(X(v), 290, f"{v:g}")
    for v in yt:
        fig.line(x0 - 5, Y(v), x0, Y(v)); fig.text(x0 - 9, Y(v) + 4, f"{v:g}", anchor="end")
    fig.text(x0 + 120, 314, xl); fig.text(x0 - 30, 46, yl, anchor="start")
    fig.text(x0 + 120, 22, title, weight="bold")
    return X, Y

X, Y = axes(55, "pore width (µm)", "conductance (mol m^{−2} s^{−1})", (0, 2, 4, 6, 8), (0, .2, .4, .6, .8), 8, .8, "A. Pore width")
ws = [8 * i / 70 for i in range(71)]
fig.path([(X(w), Y(g_pore(w))) for w in ws], BLUE, 2.4)
fig.path([(X(w), Y(2 * g_pore(w) / (2 + g_pore(w)))) for w in ws], INK, 2, dash="6 4")
fig.text(X(4.1), Y(.56), "stomata alone", color=BLUE, anchor="end")
fig.text(X(4.9), Y(.27), "with boundary layer", anchor="start")

X, Y = axes(385, "stomatal conductance (mol m^{−2} s^{−1})", "percentage of the value at 0.6", (0, .15, .3, .45, .6), (0, 25, 50, 75, 100), .6, 100, "B. Water and carbon")
k = 0.09375
A = lambda g: g / 1.6 * k / (g / 1.6 + k)
gs = [.6 * i / 70 for i in range(71)]
fig.path([(X(g), Y(100 * g / .6)) for g in gs], RED, 2.2, dash="6 4")
fig.path([(X(g), Y(100 * A(g) / A(.6))) for g in gs], GREEN, 2.4)
fig.text(X(.17), Y(82), "CO_2 uptake", color=GREEN)
fig.text(X(.38), Y(38), "transpiration", color=RED, anchor="start")
fig.save(__file__)
