"""Depletion of nitrate and phosphate in soil near a root surface after 10 days of uptake.

Planar diffusion to a perfect sink, C/C0 = erf(x / (2 sqrt(D t))), effective diffusion coefficients
5e-10 (nitrate) and 1e-13 m^2/s (phosphate). Used by content/botany/plant-physiology/plant-mineral-nutrition.md.
"""
import sys
from math import erf, log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

t = 10 * 86400
fig = Svg(660, 370, font=13)
X = lambda mm: 75 + 550 * (log10(mm) + 2) / 4      # 0.01 to 100 mm
Y = lambda c: 230 - 180 * c
fig.line(75, 230, 625, 230); fig.line(75, 230, 75, 50)
for v in (.01, .1, 1, 10, 100):
    fig.line(X(v), 230, X(v), 235); fig.text(X(v), 250, f"{v:g}")
for v in (0, 25, 50, 75, 100):
    fig.line(70, Y(v / 100), 75, Y(v / 100)); fig.text(65, Y(v / 100) + 4, str(v), anchor="end")
fig.text(75, 28, "concentration left in the soil solution (% of the initial value)", anchor="start")
fig.text(350, 271, "distance from the root surface (mm, logarithmic scale)")
xs = [10 ** (-2 + 4 * i / 80) for i in range(81)]
for D, col, dash in ((1e-13, RED, None), (5e-10, BLUE, "7 4")):
    fig.path([(X(x), Y(erf(x * 1e-3 / (2 * sqrt(D * t))))) for x in xs], col, 2.4, dash)
fig.text(X(.2), Y(.62), "phosphate", color=RED, anchor="end")
fig.text(X(13), Y(.62), "nitrate", color=BLUE, anchor="end")
for y, end, col, s in ((300, .5, GREEN, "reach of root hairs, about 0.5 mm"), (335, 50, OCHRE, "reach of mycorrhizal hyphae, centimetres")):
    fig.line(75, y, X(end), y, col, 6)
    fig.text(75, y + 20, s, color=INK, anchor="start")
fig.save(__file__)
