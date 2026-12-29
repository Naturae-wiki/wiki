"""Left: a consumer's need for food and the food peak, before and after a warming to which the two
respond by different numbers of days. Right: heat dose (degree heating weeks) of a reef in one
summer and in the same summer 0.5 degrees warmer.
Used by ecology/conservation/climate-change-and-species."""
from math import exp
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 400)

# left: two rows, need centred on 0 and food peak d days earlier
w = 5
X = lambda d: 40 + (d + 24) * 270 / 44
g = lambda t, m: exp(-(t - m) ** 2 / (2 * w * w))
ts = [-24 + 44 * i / 60 for i in range(61)]
fig.text(175, 22, "Timing of food and need", weight="bold")
for base, food, need, label in ((180, 0, 0, "before"), (330, -10, -4, "2 °C warmer")):
    Y = lambda u: base - 95 * u
    fig.path([(X(t), Y(min(g(t, food), g(t, need)))) for t in ts if min(g(t, food), g(t, need)) > 0.01], "none", 0, fill="#ddd3bf", close=True)
    fig.path([(X(t), Y(g(t, food))) for t in ts], GREEN, 2.4)
    fig.path([(X(t), Y(g(t, need))) for t in ts], RED, 2.4, dash="7 4")
    fig.line(40, base, 310, base)
    for d in (-20, -10, 0, 10, 20):
        fig.line(X(d), base, X(d), base + 5)
        fig.text(X(d), base + 19, f"{d}".replace("-", "−"), size=13)
    fig.text(44, base - 105, label, anchor="start", italic=True)
fig.text(X(-14.5), 330 - 80, "food", color=GREEN, anchor="end")
fig.text(X(1), 330 - 80, "need", color=RED, anchor="start")
fig.text(X(6), 180 - 70, "both", anchor="start")
fig.text(175, 378, "days from the old peak")

# right: accumulated dose
anomaly = [0.4, 0.8, 1.2, 1.4, 1.7, 2.0, 1.6, 1.1, 0.9, 0.5]
X2 = lambda k: 400 + 24 * k
Y2 = lambda v: 330 - 16.5 * v
fig.text(520, 22, "Heat dose of a reef", weight="bold")
fig.text(352, 42, "DHW (°C·weeks)", size=13, anchor="start")
fig.line(400, 55, 400, 330)
fig.line(400, 330, 645, 330)
for v in (0, 4, 8, 12, 16):
    fig.line(395, Y2(v), 400, Y2(v))
    fig.text(391, Y2(v) + 5, str(v), size=13, anchor="end")
for k in range(0, 11, 2):
    fig.line(X2(k), 330, X2(k), 335)
    fig.text(X2(k), 349, str(k), size=13)
fig.text(520, 378, "week of the summer")
for v in (4, 8):
    fig.line(400, Y2(v), 640, Y2(v), width=1.1, dash="2 4")
for shift, c, d, label, lx, ly in ((0, BLUE, None, "this summer", 10, 9.6), (0.5, RED, "7 4", "0.5 °C warmer", 7.2, 13.9)):
    total, pts = 0, [(X2(0), Y2(0))]
    for k, a in enumerate(anomaly, 1):
        total += a + shift if a + shift >= 1 else 0
        pts.append((X2(k), Y2(total)))
    fig.path(pts, c, 2.4, dash=d)
    for p in pts[1:]:
        fig.circle(*p, 2.8, fill=c, stroke=c)
    fig.text(X2(lx), Y2(ly), label, size=13, color=c, anchor="end")
fig.save(__file__)
