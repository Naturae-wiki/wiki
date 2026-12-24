"""Top: computed chromatogram of two solutes (t_M = 1.50 min, t_R = 6.00 and 6.60 min, N = 10 000 plates)
with the quantities read from it. Bottom: two equal Gaussian peaks at resolution 0.6, 1.0 and 1.5.
Used by analytical-chemistry/separation-methods/principles-of-chromatography.
"""
import sys
from math import exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 420)
N, tm, t1, t2 = 10000, 1.5, 6.0, 6.6
X = lambda t: 50 + 75 * t
base, top = 210, 125


def peak(t, tr, height):
    s = tr / sqrt(N)
    return height * exp(-((t - tr) / s) ** 2 / 2)


def signal(t):
    return peak(t, tm, 45) + peak(t, t1, top) + peak(t, t2, top * t1 / t2)


ts = [0, tm - .07] + [tm - .06 + .01 * i for i in range(13)] + [tm + .07, 5.7]
ts += [5.72 + .02 * i for i in range(62)] + [7.8]
fig.path([(X(t), base - signal(t)) for t in ts], BLUE, 2)
fig.line(X(0), base + 1, X(7.8), base + 1)
for t in range(8):
    fig.line(X(t), base + 1, X(t), base + 6)
    fig.text(X(t), base + 21, str(t), 13)
fig.text(X(3.75), base + 40, "time after injection / min", 13)
fig.text(X(tm) + 10, base - 38, "unretained marker", 13, anchor="start")
for t, y, lab in ((tm, 130, "t_M"), (t1, 62, "t_{R,1}"), (t2, 40, "t_{R,2}")):
    fig.arrow(X(0), y, X(t), y, INK, 1.2)
    fig.text(X(min(t, 6) / 2), y - 6, lab, 14)
    fig.line(X(t), y - 5, X(t), base - (45 if t == tm else top * t1 / t) - 2, INK, 1, "3 3")
fig.line(X(0), 34, X(0), base, INK, 1)
fig.text(X(6.95), 150, "area: amount", 13, anchor="start")
for x0, rs in ((120, .6), (330, 1.0), (540, 1.5)):
    s, b, h = 16, 380, 75
    d = 4 * s * rs  # distance of the maxima
    pts = [x0 - 100 + 4 * i for i in range(51)]
    g = lambda x, c: h * exp(-((x - c) / s) ** 2 / 2)
    a, c = x0 - d / 2, x0 + d / 2
    fig.path([(x, b - g(x, a)) for x in pts], RED, 1.2, "5 3")
    fig.path([(x, b - g(x, c)) for x in pts], RED, 1.2, "5 3")
    fig.path([(x, b - g(x, a) - g(x, c)) for x in pts], INK, 2)
    fig.line(x0 - 100, b, x0 + 100, b, INK, 1)
    fig.text(x0, b + 24, f"R_s = {rs:.1f}", 15)
fig.save(__file__)
