"""Annual rainfall ranges of eight biomes (Biology 2e and Concepts of Biology) against a representative
biotemperature chosen for each, with lines of constant ratio of rainfall to potential
evapotranspiration, taken as 58.93 mm per degree of biotemperature (Holdridge). Log scales.
Used by content/ecology/ecosystems-and-biosphere/terrestrial-biomes.md
"""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

T0, T1, P0, P1 = 1.3, 32, 20, 6000
X = lambda t: 70 + 565 * log(t / T0) / log(T1 / T0)
Y = lambda p: 345 - 315 * log(p / P0) / log(P1 / P0)
fig = Svg(660, 400, 13)
fig.line(70, 30, 70, 345)
fig.line(70, 345, 635, 345)
for p in (30, 100, 300, 1000, 3000):
    fig.line(65, Y(p), 70, Y(p))
    fig.text(61, Y(p) + 4, str(p), anchor="end")
for t in (1.5, 3, 6, 12, 24):
    fig.line(X(t), 345, X(t), 350)
    fig.text(X(t), 366, str(t))
fig.text(352, 390, "biotemperature (°C, log scale)")
fig.text(70, 20, "rainfall (mm per year, log scale)", anchor="start")
for a, dash in ((0.2, "7 4"), (0.5, "3 4"), (1, None)):
    t0 = max(T0, P0 / (58.93 * a))
    fig.line(X(t0), Y(58.93 * t0 * a), X(T1), Y(58.93 * T1 * a), OCHRE, 1.5, dash)
fig.text(X(1.36), Y(116), "P/E_p = 1", color=OCHRE, anchor="start")
fig.text(X(1.36), Y(57), "0.5", color=OCHRE, anchor="start")
fig.text(X(1.36), Y(23.5), "0.2", color=OCHRE, anchor="start")
B = [("tundra", 2, 150, 250, GREEN, 1), ("boreal forest", 4.2, 400, 1000, GREEN, -1),
     ("temperate forest", 9, 750, 1500, GREEN, -1), ("temperate grassland", 8, 250, 750, BLUE, -1),
     ("chaparral", 15, 650, 750, RED, -1), ("savanna", 25, 510, 1270, BLUE, 1),
     ("tropical rainforest", 25, 2500, 4500, GREEN, -1), ("subtropical desert", 22, 20, 300, RED, -1)]
for name, t, lo, hi, c, side in B:
    fig.rect(X(t) - 5, Y(hi), 10, Y(lo) - Y(hi), fill=c, stroke=c)
    mid = (lo * hi) ** 0.5
    y = Y(mid) + 4
    if name == "savanna":
        fig.text(X(t), Y(lo) + 17, name, color=c)
    elif name == "chaparral":
        fig.text(X(t), Y(hi) - 7, name, color=c, box=True)
    elif name in ("tundra", "boreal forest", "temperate forest"):
        fig.text(X(t), Y(hi) - 7, name, color=c)
    elif name == "temperate grassland":
        fig.text(X(t), Y(lo) + 17, name, color=c, box=True)
    else:
        fig.text(X(t) - 12, y, name, color=c, anchor="end", box=True)
fig.save(__file__)
