"""Two calculations on the latitudinal diversity gradient.

Left: share of species present at each latitude if ranges are placed at random between the poles,
2x(1-x) with x = (latitude + 90)/180 (mid-domain effect), and area of a band of given latitude relative
to one at the equator, cos(latitude).
Right: species on a logarithmic axis for a net rate of 0.071 per Myr over 35 Myr (A), 0.050 over 35 Myr (B)
and 0.050 starting 14.6 Myr later (C). A/B (rate) and B/C (time) are both 2.08 today. Illustrative rates.
Used by content/ecology/communities/latitudinal-diversity-gradient.md
"""
import sys
from math import cos, exp, log, radians
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

RATIO = 52 / 25
R = 0.05
SPAN = 35.0
R_TROP = R + log(RATIO) / SPAN
LAG = log(RATIO) / R

fig = Svg(660, 370, font=13)
L, T, W, H = 50, 60, 250, 235
px = lambda a: L + W * (a + 90) / 180
py = lambda v: T + H * (1 - v)
fig.text(10, 24, "Geometry alone", anchor="start", weight="bold")
fig.line(L, T, L, T + H)
fig.line(L, T + H, L + W, T + H)
for v in (0, 0.25, 0.5, 0.75, 1):
    fig.line(L - 4, py(v), L, py(v))
    fig.text(L - 8, py(v) + 4, f"{v:g}", anchor="end")
for a, s in ((-90, "90°S"), (-45, "45°S"), (0, "0°"), (45, "45°N"), (90, "90°N")):
    fig.line(px(a), T + H, px(a), T + H + 4)
    fig.text(px(a), T + H + 19, s)
fig.text(L + W / 2, T + H + 40, "latitude")
la = [-90 + 3 * i for i in range(61)]
fig.path([(px(a), py(cos(radians(a)))) for a in la], BLUE, 2.2, "7 4")
fig.path([(px(a), py(2 * ((a + 90) / 180) * (1 - (a + 90) / 180))) for a in la], RED, 2.4)
fig.text(px(0), py(0.80), "relative area", color=BLUE)
fig.text(px(0), py(0.73), "of a band", color=BLUE)
fig.text(px(0), py(0.32), "share of species,", color=RED)
fig.text(px(0), py(0.25), "random ranges", color=RED)

L2, W2 = 375, 170
qx = lambda t: L2 + W2 * (t + SPAN) / SPAN
qy = lambda n: T + H * (1 - log(n) / log(13))
fig.text(L2 - 40, 24, "Species, from rate or from time (log scale)", anchor="start", weight="bold")
fig.line(L2, T, L2, T + H)
fig.line(L2, T + H, L2 + W2, T + H)
for n in (1, 2, 5, 10):
    fig.line(L2 - 4, qy(n), L2, qy(n))
    fig.text(L2 - 8, qy(n) + 4, str(n), anchor="end")
for t in (-35, -20, -10, 0):
    fig.line(qx(t), T + H, qx(t), T + H + 4)
    fig.text(qx(t), T + H + 19, str(-t))
fig.text(L2 + W2 / 2, T + H + 40, "millions of years ago")
for r, lag, col, dash, name in ((R_TROP, 0, RED, None, ("A: faster,", "early start")),
                                (R, 0, BLUE, "7 4", ("B: slower,", "early start")),
                                (R, LAG, GREEN, "2 4", ("C: slower,", "late start"))):
    end = exp(r * (SPAN - lag))
    fig.path([(qx(lag - SPAN), qy(1)), (qx(0), qy(end))], col, 2.4, dash)
    fig.text(qx(0) + 7, qy(end) + 1, name[0], anchor="start", color=col)
    fig.text(qx(0) + 7, qy(end) + 16, name[1], anchor="start", color=col)
fig.save(__file__)
