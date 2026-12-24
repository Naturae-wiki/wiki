"""The waggle dance code, and a model in which signal cost keeps displays honest.

Left: a waggle run 40 degrees right of vertical on the comb points 40 degrees clockwise of the sun's azimuth.
Right: benefit b s and cost c s^2 / q for two males, q = 1 and q = 2 (b = 2, c = 1); optimum s = b q / (2 c).
Used by content/zoology/animal-behaviour/animal-communication.md
"""
import sys
from math import cos, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 350, 13)
A = radians(40)


def ray(x, y, r, a=A):
    return x + r * sin(a), y - r * cos(a)


# left: comb and field
fig.text(80, 24, "On the comb", weight="bold")
fig.text(235, 24, "Outside", weight="bold")
for x0, top in ((60, "up"), (215, "sun")):
    fig.line(x0, 250, x0, 80, INK, 1.4, "5 4")
    fig.text(x0, 70, top, color=OCHRE if top == "sun" else INK)
    fig.path([ray(x0, 250, 50, A * k / 12) for k in range(13)], INK, 1.2)
    fig.text(x0 + 24, 188, "40°")
    fig.arrow(x0, 250, *ray(x0, 250, 140), RED if top == "up" else GREEN, 2.4)
fig.text(120, 126, "waggle run", color=RED)
fig.text(290, 126, "food", color=GREEN)
fig.text(60, 270, "dancer")
fig.text(215, 270, "hive")
fig.text(155, 305, "angle to the vertical = angle to the sun")
fig.text(155, 325, "longer waggle run = greater distance")

# right: cost and benefit
X0, X1, Y0, Y1 = 385, 640, 285, 50
def px(s): return X0 + (X1 - X0) * s / 3
def py(w): return Y0 - (Y0 - Y1) * w / 6
fig.text(512, 24, "Cost and benefit of display", weight="bold")
fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1)
for s in (0, 1, 2, 3):
    fig.text(px(s), Y0 + 18, str(s))
for w in (0, 2, 4, 6):
    fig.text(X0 - 8, py(w) + 4, str(w), anchor="end")
fig.text(512, Y0 + 40, "display intensity s")
fig.path([(px(0), py(0)), (px(3), py(6))], GREEN, 2)
for q, col, dash, smax in ((1, RED, "6 4", 6 ** .5), (2, BLUE, None, 3)):
    fig.path([(px(smax * k / 60), py((smax * k / 60) ** 2 / q)) for k in range(61)], col, 2, dash)
    s = q
    fig.line(px(s), py(s * s / q), px(s), py(2 * s), INK, 1.4, "2 3")
    fig.circle(px(s), py(2 * s), 4, INK)
    fig.circle(px(s), py(s * s / q), 4, INK)
fig.text(px(1.0) - 6, py(2) - 10, "gain 1", anchor="end")
fig.text(px(2.0) + 8, py(1.45), "gain 2", anchor="start")
fig.text(px(2.98), py(5.75) - 14, "benefit", color=GREEN, anchor="end")
fig.text(px(1.62), py(5.4), "cost, q = 1", color=RED, anchor="end")
fig.text(px(2.98), py(.6), "cost, q = 2", color=BLUE, anchor="end")
fig.save(__file__)
