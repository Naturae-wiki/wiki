"""Left: dating from a calibrated clock: substitutions separating two sequences against time since the
split, 120 at 30 Myr, with the band of one Poisson standard deviation, and a pair with 50.
Right: observed proportion of different sites, 3/4 (1 - exp(-4d/3)) with d = 2rT, for a slow and a fast gene.
Used by content/evolutionary-biology/speciation-and-phylogeny/molecular-clock.md
"""
from math import exp, sqrt
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 345)
X, Y = (lambda t: 60 + 6.6 * t), (lambda k: 285 - 1.55 * k)
rate = 120 / 30
fig.text(175, 24, "Calibrate, then read a date", 14, weight="bold")
ts = [i * 38 / 30 for i in range(31)]
fig.path([(X(t), Y(rate * t + sqrt(rate * t))) for t in ts]
         + [(X(t), Y(rate * t - sqrt(rate * t) if t > 0.25 else 0)) for t in reversed(ts)], "none", 0, fill="#d9e2ea", close=True)
fig.path([(X(0), Y(0)), (X(38), Y(rate * 38))], BLUE, 2.4)
fig.line(60, 285, 315, 285, INK, 1.2)
fig.line(60, 285, 60, 40, INK, 1.2)
for t in (0, 10, 20, 30):
    fig.line(X(t), 285, X(t), 290, INK, 1.2)
    fig.text(X(t), 305, str(t), 13)
for k in (0, 50, 100, 150):
    fig.line(55, Y(k), 60, Y(k), INK, 1.2)
    fig.text(51, Y(k) + 5, str(k), 13, anchor="end")
fig.circle(X(30), Y(120), 6, fill=RED, stroke=RED)
fig.text(X(30) - 14, Y(120) - 22, "fossil calibration", 13, RED, "end")
fig.line(60, Y(50), X(12.5), Y(50), INK, 1.6, "5 4")
fig.arrow(X(12.5), Y(50), X(12.5), 284, INK, 1.6, "5 4")
fig.text(X(12.5) + 9, 262, "12.5 Myr", 13, anchor="start")
fig.text(187, 330, "time since the split (Myr); vertical: substitutions", 13)

X, Y = (lambda t: 400 + 1.15 * t), (lambda p: 285 - 285 * p)
fig.text(515, 24, "Differences saturate", 14, weight="bold")
fig.line(400, 285, 635, 285, INK, 1.2)
fig.line(400, 285, 400, 40, INK, 1.2)
for t in (0, 50, 100, 150, 200):
    fig.line(X(t), 285, X(t), 290, INK, 1.2)
    fig.text(X(t), 305, str(t), 13)
for p in (0, 0.25, 0.5, 0.75):
    fig.line(395, Y(p), 400, Y(p), INK, 1.2)
    fig.text(391, Y(p) + 5, f"{p:g}", 13, anchor="end")
fig.line(400, Y(0.75), 635, Y(0.75), INK, 1.2, "2 4")
for r, col in ((0.001, BLUE), (0.01, RED)):
    end = min(200, 0.8 / (2 * r))
    fig.line(X(0), Y(0), X(end), Y(2 * r * end), col, 1.4, "6 4")
    fig.path([(X(t), Y(0.75 * (1 - exp(-8 * r * t / 3)))) for t in [200 * i / 60 for i in range(61)]], col, 2.4)
fig.text(X(118), Y(0.63), "fast gene", 13, RED, "start")
fig.text(X(128), Y(0.13), "slow gene", 13, BLUE, "start")
fig.text(515, 330, "time (Myr); vertical: differing sites", 13)
fig.save(__file__)
