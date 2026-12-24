"""Flight range against fuel, and the clock-shift test of the sun compass.

Left: range Y = K ln(1/(1 - f)), K = e eta (L/D) / g, with e = 39 MJ/kg, eta = 0.23, L/D = 12; dashed: Y = K f.
Right: a bird that flies south at noon; with its clock 6 h slow it takes the noon sun for the 6 a.m. sun
(azimuth 90 degrees) and turns 90 degrees clockwise of it, that is to the west.
Used by content/zoology/animal-behaviour/animal-migration.md
"""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 350, 13)
K = 39e6 * 0.23 * 12 / 9.81 / 1e6  # thousand km
print("K =", K, "f=0.4:", K * log(1 / 0.6), "f=0.2:", K * log(1 / 0.8))
X0, X1, Y0, Y1 = 65, 325, 285, 50
def px(f): return X0 + (X1 - X0) * f / 0.6
def py(y): return Y0 - (Y0 - Y1) * y / 10
fig.text(195, 24, "Range without refuelling", weight="bold")
fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1)
for f in (0, 0.2, 0.4, 0.6):
    fig.text(px(f), Y0 + 18, f"{f:g}")
for y in (0, 2, 4, 6, 8, 10):
    fig.text(X0 - 8, py(y) + 4, str(y), anchor="end")
fig.text(195, Y0 + 40, "fat as a fraction of take-off mass")
fig.text(X0 - 40, 40, "thousand km", anchor="start")
fig.path([(px(0), py(0)), (px(.6), py(.6 * K))], OCHRE, 1.8, "6 4")
fig.path([(px(.01 * k), py(K * log(1 / (1 - .01 * k)))) for k in range(60)], BLUE, 2.4)
fig.circle(px(.4), py(K * log(1 / .6)), 4.5, INK)
fig.text(px(.4) - 10, py(K * log(1 / .6)) - 6, "example", anchor="end")
fig.text(px(.6), py(1.9), "if weight stayed constant", color=OCHRE, anchor="end")

fig.text(510, 24, "Sun compass at true noon", weight="bold")
for cx, lab, sub in ((430, "clock right", "flies south"), (585, "clock 6 h slow", "flies west")):
    fig.text(cx, 52, lab)
    fig.circle(cx, 165, 55, "none", "#b8b0a3")
    for dx, dy, t in ((0, -64, "N"), (65, 5, "E"), (-65, 5, "W")):
        fig.text(cx + dx, 165 + dy, t)
    fig.circle(cx, 262, 10, "#f0d9a8", OCHRE)
    fig.text(cx + 16, 267, "Sun", color=OCHRE, anchor="start")
    fig.text(cx + 14, 236, "S")
    fig.line(cx, 224, cx, 249, OCHRE, 1.4, "3 4")
    fig.text(cx, 310, sub, weight="bold")
fig.arrow(430, 165, 430, 218, BLUE, 2.6)
fig.arrow(585, 165, 532, 165, RED, 2.6)
fig.save(__file__)
