"""Oxygen pressure along a gas exchanger with cocurrent and countercurrent flow (equal capacity rates,
N = 4), and share of the maximum transfer against N for three flow arrangements.

Used by content/zoology/comparative-physiology/gas-exchange-in-animals.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

PW, PV, N = 150, 30, 4
D = PW - PV
fig = Svg(660, 300, font=13)


def panel(x0, title, water, blood, back):
    X = lambda t: x0 + 145 * t
    Y = lambda p: 240 - 1.2 * p
    fig.text(x0 + 72, 22, title, 14, weight="bold")
    fig.rect(x0, Y(160), 145, 192, stroke="#999999", width=1)
    ts = [i / 60 for i in range(61)]
    fig.path([(X(t), Y(water(t))) for t in ts], BLUE, 2.4)
    fig.path([(X(t), Y(blood(t))) for t in ts], RED, 2.4, dash="6 4")
    fig.arrow(x0 + 40, 258, x0 + 105, 258, BLUE)
    fig.text(x0 + 35, 262, "water", color=BLUE, anchor="end")
    a, b = (105, 40) if back else (40, 105)
    fig.arrow(x0 + a, 278, x0 + b, 278, RED, dash="6 4")
    fig.text(x0 + 35, 282, "blood", color=RED, anchor="end")
    return X, Y


e = D / 2
X, Y = panel(50, "Cocurrent", lambda t: 90 + e * exp(-2 * N * t), lambda t: 90 - e * exp(-2 * N * t), False)
for p in (0, 50, 100, 150):
    fig.line(46, Y(p), 50, Y(p), "#999999", 1)
    fig.text(43, Y(p) + 4.5, str(p), anchor="end")
fig.raw('<text transform="translate(12 144) rotate(-90)" font-size="13" fill="%s" text-anchor="middle">'
        'oxygen pressure (mmHg)</text>' % INK)
fig.text(X(.62), Y(90) - 8, "both end at 90")
g = D * N / (1 + N)
X, Y = panel(235, "Countercurrent", lambda t: PW - g * t, lambda t: PW - g * t - D / (1 + N), True)
fig.text(X(.42), Y(140), "blood leaves", anchor="start")
fig.text(X(.42), Y(140) + 16, "at 126", anchor="start")
fig.text(X(.05), Y(22), "water leaves at 54", anchor="start")

x0 = 430
X = lambda n: x0 + 21 * n
Y = lambda s: 240 - 192 * s
fig.text(x0 + 105, 22, "Share of the maximum", 14, weight="bold")
fig.rect(x0, 48, 210, 192, stroke="#999999", width=1)
for s in (0, .5, 1):
    fig.text(x0 - 5, Y(s) + 4.5, f"{100 * s:.0f}%", anchor="end", size=13)
for n in range(0, 11, 2):
    fig.text(X(n), 257, str(n))
fig.text(x0 + 105, 280, "transfer units, N")
ns = [i / 8 for i in range(81)]
fig.path([(X(n), Y(n / (1 + n))) for n in ns], BLUE, 2.4)
fig.path([(X(n), Y(1 - exp(-(1 - exp(-n))))) for n in ns], GREEN, 2.4, dash="8 3 2 3")
fig.path([(X(n), Y((1 - exp(-2 * n)) / 2)) for n in ns], RED, 2.4, dash="6 4")
fig.text(X(3.2), Y(.885), "countercurrent", color=BLUE)
fig.text(X(7.7), Y(.67), "crosscurrent", color=GREEN)
fig.text(X(7.7), Y(.43), "cocurrent", color=RED)
fig.save(__file__)
