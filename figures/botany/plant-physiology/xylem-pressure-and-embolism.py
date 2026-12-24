"""Left: xylem pressure against height in a model 30 m tree, without flow and at midday.
Right: illustrative vulnerability curve, percentage loss of conductance against tension.
Used by content/botany/plant-physiology/transpiration-and-cohesion-tension.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

RHO_G = 998 * 9.81 / 1e6                                # MPa/m
FRICTION = 32 * 1.0e-3 * 2e-3 / (60e-6) ** 2 / 1e6      # MPa/m, tube of 60 um at 2 mm/s
P0, H, P50, S = -0.3, 30, 2.5, 2.5                      # MPa, m, MPa, 1/MPa

fig = Svg(660, 370, font=14)
X = lambda p: 60 + (p + 1.4) / 1.4 * 230
Y = lambda h: 310 - h / H * 240
fig.line(60, 310, 290, 310)
fig.line(60, 310, 60, 70)
for p in (-1.2, -0.8, -0.4, 0):
    fig.line(X(p), 310, X(p), 315)
    fig.text(X(p), 331, f"{p:g}".replace("-", "−"), 13)
for h in (0, 10, 20, 30):
    fig.line(55, Y(h), 60, Y(h))
    fig.text(50, Y(h) + 5, str(h), 13, anchor="end")
fig.text(175, 356, "xylem pressure (MPa)")
fig.text(16, 50, "height (m)", anchor="start")
fig.text(175, 24, "Model 30 m tree", weight="bold")
fig.path([(X(P0), Y(0)), (X(P0 - RHO_G * H), Y(H))], BLUE, 2.2, "7 4")
fig.path([(X(P0), Y(0)), (X(P0 - (RHO_G + FRICTION) * H), Y(H))], RED, 2.4)
fig.text(X(P0 - RHO_G * H) + 6, 62, "no flow", color=BLUE)
fig.text(X(P0 - (RHO_G + FRICTION) * H) + 2, 62, "midday", color=RED)

U = lambda t: 400 + t / 5 * 235
V = lambda c: 310 - c / 100 * 240
loss = lambda t: 100 / (1 + exp(-S * (t - P50)))
fig.line(400, 310, 635, 310)
fig.line(400, 310, 400, 70)
for t in range(6):
    fig.line(U(t), 310, U(t), 315)
    fig.text(U(t), 331, "0" if t == 0 else f"−{t}", 13)
for c in (0, 50, 100):
    fig.line(395, V(c), 400, V(c))
    fig.text(390, V(c) + 5, str(c), 13, anchor="end")
fig.text(517, 356, "xylem pressure (MPa)")
fig.text(352, 50, "conductance lost (%)", anchor="start")
fig.text(517, 24, "Spread of embolism", weight="bold")
fig.path([(U(i / 14), V(loss(i / 14))) for i in range(71)], INK, 2.4)
fig.line(400, V(50), U(P50), V(50), INK, 1.2, "4 4")
fig.line(U(P50), V(50), U(P50), 310, INK, 1.2, "4 4")
fig.text(U(P50) + 10, V(50) + 5, "P_50", anchor="start")
fig.save(__file__)
