"""Left: resting power of a 20 g endotherm (regulating, and torpid with body temperature following the air)
and of a 20 g ectotherm against air temperature, from the simple model of the page.
Right: blood temperatures along a balanced countercurrent heat exchanger with N = 9.

Used by content/zoology/comparative-physiology/ectothermy-and-endothermy.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

BMR, C, TB = 0.18, 0.026, 37          # W, W/K, deg C
ECTO = 0.018                          # W at 37 deg C
Q10 = 2
GRID = "#d9d2c5"
fig = Svg(660, 370, font=13)

# left panel, logarithmic power axis
X = lambda t: 58 + t / 40 * 270
Y = lambda p: 310 - (log10(p) + 3) / 3 * 250
for t in range(0, 41, 10):
    fig.line(X(t), 310, X(t), 60, GRID, 1)
    fig.text(X(t), 328, str(t))
for p, s in ((0.001, "0.001"), (0.01, "0.01"), (0.1, "0.1"), (1, "1")):
    fig.line(X(0), Y(p), X(40), Y(p), GRID, 1)
    fig.text(X(0) - 6, Y(p) + 4, s, anchor="end")
fig.line(X(0), 310, X(40), 310)
fig.line(X(0), 310, X(0), 60)
fig.text(193, 350, "air temperature (°C)")
fig.text(193, 22, "Resting power of a 20 g animal", weight="bold")
fig.text(20, 48, "power (W)", anchor="start")
ts = [i / 2 for i in range(0, 71)]
fig.path([(X(t), Y(max(BMR, C * (TB - t)))) for t in ts], RED, 2.6)
fig.path([(X(t), Y(BMR * Q10 ** ((t - TB) / 10))) for t in ts if 5 <= t <= 30], INK, 2, "8 5")
fig.path([(X(t), Y(ECTO * Q10 ** ((t - TB) / 10))) for t in ts], BLUE, 2.6, "2 5")
fig.text(X(27.5), Y(0.62), "endotherm, regulating", color=RED)
fig.text(X(25), Y(0.030), "same animal, torpid")
fig.text(X(24), Y(0.0036), "ectotherm", color=BLUE)

# right panel, exchanger
N, TF = 9, 2
D = (38 - TF) / (1 + N)
U = lambda x: 420 + x * 215
V = lambda t: 310 - t / 40 * 250
for t in range(0, 41, 10):
    fig.line(U(0), V(t), U(1), V(t), GRID, 1)
    fig.text(U(0) - 6, V(t) + 4, str(t), anchor="end")
fig.line(U(0), 310, U(1), 310)
fig.line(U(0), 310, U(0), 60)
fig.text(527, 22, "Countercurrent exchanger in a leg", weight="bold")
fig.text(382, 48, "blood temperature (°C)", anchor="start")
fig.text(U(0), 328, "body end", anchor="start")
fig.text(U(1), 328, "foot end", anchor="end")
art = lambda x: 38 - N * D * x
vei = lambda x: art(x) - D
fig.arrow(U(0), V(art(0)), U(1), V(art(1)), RED, 2.6)
fig.arrow(U(1), V(vei(1)), U(0), V(vei(0)), BLUE, 2.6, "7 4")
fig.text(U(0.42), V(28.5), "artery, to foot", color=RED, anchor="start")
fig.text(U(0.04), V(13), "vein, to body", color=BLUE, anchor="start")
fig.text(U(0) + 10, V(38) - 4, f"{art(0):.0f}", color=RED, anchor="start")
fig.text(U(0) + 5, V(vei(0)) + 48, f"{vei(0):.1f}", color=BLUE, anchor="start")
fig.text(U(1) + 6, V(art(1)) - 14, f"{art(1):.1f}", color=RED)
fig.text(U(1) - 26, V(vei(1)) - 1, f"{vei(1):.0f}", color=BLUE)
fig.save(__file__)
