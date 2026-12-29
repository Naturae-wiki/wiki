"""Monthly water balance of two invented climates with the same temperatures and the same 600 mm of
rain a year, falling in winter or in summer; the soil stores at most 100 mm. Repeated until the
year closes. Used by content/ecology/ecosystems-and-biosphere/terrestrial-biomes.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

T = [8, 9, 11, 14, 18, 22, 25, 25, 21, 17, 12, 9]
WINTER = [95, 85, 75, 50, 25, 8, 2, 5, 30, 65, 80, 80]
SUMMER = WINTER[6:] + WINTER[:6]
EP = [58.93 / 12 * t for t in T]


def balance(rain, store=100):
    s = 0
    for _ in range(20):
        e = []
        for p, ep in zip(rain, EP):
            a = min(ep, s + p)
            s = min(store, s + p - a)
            e.append(a)
    return e


fig = Svg(660, 340, 13)
Y = lambda v: 280 - v * 1.65
for k, (title, rain) in enumerate((("Rain in winter", WINTER), ("Rain in summer", SUMMER))):
    x0 = 55 + 310 * k
    X = lambda m: x0 + 12 + m * 23
    e = balance(rain)
    fig.text(x0 + 138, 24, title, 14, weight="bold")
    fig.text(x0 + 138, 43, "evaporated %.0f mm, shortfall %.0f mm" % (sum(e), sum(EP) - sum(e)))
    for m in range(12):
        fig.rect(X(m) - 8, Y(rain[m]), 16, 280 - Y(rain[m]), fill="#c9d8e4", stroke=BLUE, width=1)
        if EP[m] - e[m] > 0.5:
            fig.line(X(m), Y(e[m]), X(m), Y(EP[m]), RED, 5)
        fig.text(X(m), 297, "JFMAMJJASOND"[m])
    fig.path([(X(m), Y(EP[m])) for m in range(12)], INK, 2)
    fig.line(x0, 65, x0, 280)
    fig.line(x0, 280, x0 + 280, 280)
    for v in (0, 50, 100):
        fig.line(x0 - 5, Y(v), x0, Y(v))
        fig.text(x0 - 8, Y(v) + 4, str(v), anchor="end")
fig.text(48, 62, "mm per month", anchor="start")
fig.rect(80, 316, 16, 11, fill="#c9d8e4", stroke=BLUE, width=1)
fig.text(102, 326, "rain", anchor="start")
fig.line(165, 322, 195, 322, INK, 2)
fig.text(202, 326, "potential evapotranspiration", anchor="start")
fig.line(420, 316, 420, 328, RED, 5)
fig.text(430, 326, "demand not met", anchor="start")
fig.save(__file__)
