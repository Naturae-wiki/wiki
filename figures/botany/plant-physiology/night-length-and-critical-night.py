"""Length of the night through the year at 30, 45 and 60 degrees north (Sun as a point, no
refraction or twilight), with a critical night of 10 h.
Used by botany/plant-physiology/photoperiodism."""
import sys
from math import acos, pi, radians, sin, tan
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE


def night(day, lat):
    dec = radians(23.44 * sin(2 * pi * (day - 80) / 365))
    return 24 - 24 / pi * acos(-tan(radians(lat)) * tan(dec))


fig = Svg(660, 400, font=14)
X = lambda d: 64 + (d - 1) / 364 * 500
Y = lambda n: 340 - (n - 4) / 16 * 290
fig.line(64, 340, 564, 340)
fig.line(64, 340, 64, 50)
for n in range(4, 21, 4):
    fig.line(59, Y(n), 64, Y(n))
    fig.text(54, Y(n) + 5, str(n), 13, anchor="end")
starts = [1, 32, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335, 366]
for a, b, m in zip(starts, starts[1:], "JFMAMJJASOND"):
    fig.line(X(a), 340, X(a), 345)
    fig.text(X((a + b) / 2), 360, m, 13)
fig.text(314, 386, "month", 14)
fig.text(64, 36, "length of the night (h)", 14, anchor="start")
fig.line(64, Y(10), 564, Y(10), RED, 1.8, "7 5")
fig.text(572, Y(10) + 5, "critical 10 h", 13, RED, "start")
for lat, col, dash in ((30, OCHRE, "2 4"), (45, BLUE, None), (60, GREEN, "9 4")):
    fig.path([(X(1 + 364 * i / 80), Y(night(1 + 364 * i / 80, lat))) for i in range(81)], col, 2.4, dash)
    fig.text(572, Y(night(365, lat)) + 5, f"{lat}° N", 14, col, "start")
cross = [d for d in range(2, 366) if (night(d, 45) - 10) * (night(d - 1, 45) - 10) <= 0]
print(cross)
for d in cross:
    fig.circle(X(d), Y(10), 5, "#fbf8f2", BLUE, 2.2)
fig.save(__file__)
