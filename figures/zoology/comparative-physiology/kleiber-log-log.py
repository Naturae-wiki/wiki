"""Kleiber's line B = 3.4 M^0.75 (watts, kilograms) on logarithmic axes, with lines of slope 1 and 2/3
through the same point at 1 kg, and the power per kilogram, B/M = 3.4 M^-0.25.

Used by content/zoology/comparative-physiology/allometry-and-metabolic-scaling.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

A = 3.4
ANIMALS = [("mouse", 0.02), ("cat", 3), ("human", 70), ("elephant", 4000)]
GRID = "#d9d2c5"
SUP = {-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100", 3: "10^3", 4: "10^4", 5: "10^5"}

fig = Svg(660, 370, font=13)


def panel(x0, x1, y0, y1, lx, ly, title, ylab):
    X = lambda m: x0 + (log10(m) - lx[0]) / (lx[1] - lx[0]) * (x1 - x0)
    Y = lambda b: y0 - (log10(b) - ly[0]) / (ly[1] - ly[0]) * (y0 - y1)
    for k in range(lx[0], lx[1] + 1):
        fig.line(X(10**k), y0, X(10**k), y1, GRID, 1)
        fig.text(X(10**k), y0 + 18, SUP[k])
    for k in range(ly[0], ly[1] + 1):
        fig.line(x0, Y(10**k), x1, Y(10**k), GRID, 1)
        fig.text(x0 - 7, Y(10**k) + 4, SUP[k], anchor="end")
    fig.line(x0, y0, x1, y0)
    fig.line(x0, y0, x0, y1)
    fig.text((x0 + x1) / 2, y0 + 40, "body mass M (kg)")
    fig.text((x0 + x1) / 2, 22, title, weight="bold")
    fig.text(x0 - 34, 44, ylab, anchor="start")
    return X, Y


X, Y = panel(56, 366, 310, 56, (-2, 4), (-2, 5), "Whole animal", "B (W)")
for b, col, dash in ((1, OCHRE, "8 5"), (2 / 3, BLUE, "2 5"), (0.75, RED, None)):
    fig.path([(X(m), Y(A * m**b)) for m in (0.01, 1e4)], col, 2.4 if b == 0.75 else 1.8, dash)
fig.text(276, 92, "slope 1", color=OCHRE, box=True)
fig.text(146, 196, "slope 3/4", color=RED, weight="bold")
fig.text(92, 224, "slope 2/3", color=BLUE)
for name, m in ANIMALS:
    fig.circle(X(m), Y(A * m**0.75), 4.5, fill=INK)
for name, dx, dy in (("mouse", 34, 14), ("cat", 16, 20), ("human", 20, 24), ("elephant", -6, 44)):
    m = dict(ANIMALS)[name]
    fig.text(X(m) + dx, Y(A * m**0.75) + dy, name)

X2, Y2 = panel(430, 645, 310, 56, (-2, 4), (-1, 2), "Per kilogram", "B/M (W/kg)")
fig.path([(X2(m), Y2(A * m**-0.25)) for m in (0.01, 1e4)], RED, 2.4)
for name, m in ANIMALS:
    fig.circle(X2(m), Y2(A * m**-0.25), 4.5, fill=INK)
fig.text(X2(0.02) + 9, Y2(9.04) - 6, "mouse 9.0", anchor="start")
fig.text(X2(3) + 9, Y2(2.58) - 6, "cat 2.6", anchor="start")
fig.text(X2(70) + 9, Y2(1.18) - 6, "human 1.2", anchor="start")
fig.text(X2(4000) - 26, Y2(0.427) + 24, "elephant 0.43")
fig.text(485, 215, "slope −1/4", color=RED, weight="bold", box=True)
fig.save(__file__)
