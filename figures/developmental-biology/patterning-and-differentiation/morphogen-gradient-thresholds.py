"""Steady exponential morphogen gradient read by two thresholds, for a normal and a halved source,
and the approach to the steady profile after the source is switched on. D = 4 um^2/s, lifetime 2400 s.
Used by developmental-biology/patterning-and-differentiation/morphogen-gradients.
"""
import sys
from math import erfc, exp, log, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

D, TAU = 4.0, 2400.0
LAM = sqrt(D * TAU)


def transient(x, t):
    a, b = x / (2 * sqrt(D * t)), sqrt(t / TAU)
    return 0.5 * (exp(-x / LAM) * erfc(a - b) - exp(x / LAM) * erfc(a + b))


fig = Svg(660, 370, font=13)
W, H, BASE = 255, 220, 290


def axes(x0, title):
    fig.text(x0 + W / 2, 24, title, size=14, weight="bold")
    fig.line(x0, BASE, x0 + W, BASE)
    fig.line(x0, BASE, x0, BASE - H - 8)
    for v in (0, 100, 200, 300):
        fig.line(x0 + v * W / 300, BASE, x0 + v * W / 300, BASE + 5)
        fig.text(x0 + v * W / 300, BASE + 20, str(v))
    fig.text(x0 + W / 2, BASE + 40, "distance from source, x (µm)")
    for v in (0, 0.5, 1):
        fig.line(x0 - 5, BASE - v * H, x0, BASE - v * H)
        fig.text(x0 - 9, BASE - v * H + 4, f"{v:g}", anchor="end")
    fig.text(x0 + 4, 48, "C / C_0", anchor="start")


def curve(x0, f, color, dash=None):
    fig.path([(x0 + 3 * i * W / 300, BASE - f(3 * i) * H) for i in range(101)], color, 2.2, dash)


A, B = 50, 385
axes(A, "Thresholds and source strength")
for c, name in ((0.4, "threshold 1"), (0.15, "threshold 2")):
    y = BASE - c * H
    fig.line(A, y, A + W, y, OCHRE, 1.2, "2 4")
    fig.text(A + W, y - 6, name, color=OCHRE, anchor="end")
    for s, col, dash in ((1, BLUE, None), (0.5, RED, "6 4")):
        x = A + LAM * log(s / c) * W / 300
        fig.circle(x, y, 4, fill=col, stroke=col)
curve(A, lambda x: exp(-x / LAM), BLUE)
curve(A, lambda x: 0.5 * exp(-x / LAM), RED, "6 4")
fig.line(A + 95, 88, A + 125, 88, BLUE, 2.2)
fig.text(A + 131, 92, "normal source", color=BLUE, anchor="start")
fig.line(A + 95, 110, A + 125, 110, RED, 2.2, "6 4")
fig.text(A + 131, 114, "half source", color=RED, anchor="start")

axes(B, "Approach to the steady state")
rows = ((10, GREEN, "2 4"), (40, RED, "7 4"), (120, OCHRE, "10 3 2 3"))
for i, (m, col, dash) in enumerate(rows):
    curve(B, lambda x: transient(x, 60 * m), col, dash)
    fig.line(B + 115, 88 + 22 * i, B + 150, 88 + 22 * i, col, 2.2, dash)
    fig.text(B + 157, 92 + 22 * i, f"{m} min", color=col, anchor="start")
curve(B, lambda x: exp(-x / LAM), BLUE)
fig.line(B + 115, 154, B + 150, 154, BLUE, 2.2)
fig.text(B + 157, 158, "steady", color=BLUE, anchor="start")
fig.text(330, 358, "Computed with D = 4 µm^2/s and lifetime 40 min, so λ = 98 µm")
fig.save(__file__)
if __name__ == "__main__":
    print("lambda", LAM, "shift", LAM * log(2))
    for x in (0, 100, 300):
        print(x, [round(transient(x, 60 * m) / exp(-x / LAM), 3) for m in (10, 40, 120)])
        n = 40000; dt = 60000 / n
        print(" mean time/tau", sum(1 - transient(x, (i + .5) * dt) / exp(-x / LAM) for i in range(n)) * dt / TAU, 0.5 * (1 + x / LAM))
