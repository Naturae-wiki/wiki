"""Left: fraction of species lost against time at constant extinction rates, with the 75% line.
Right: fraction of species lost against fraction of habitat lost, from the species-area relation.
Used by ecology/conservation/biodiversity-loss."""
from math import exp, log10
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 350)

# left: logarithmic time axis, 100 yr to 10 million yr
X = lambda t: 62 + (log10(t) - 2) * 268 / 5
Y = lambda f: 280 - 230 * f
fig.text(196, 22, "Loss at a constant rate", weight="bold")
fig.line(62, 50, 62, 280)
fig.line(62, 280, 330, 280)
for f in (0, 0.25, 0.5, 0.75, 1):
    fig.line(57, Y(f), 62, Y(f))
    fig.text(53, Y(f) + 5, f"{100 * f:g}", size=13, anchor="end")
for k in range(2, 8):
    fig.line(X(10 ** k), 280, X(10 ** k), 285)
    fig.text(X(10 ** k), 302, f"10^{k}", size=13)
fig.text(196, 328, "time (years)")
fig.text(20, 40, "species lost (%)", size=13, anchor="start")
fig.line(62, Y(0.75), 330, Y(0.75), width=1.1, dash="2 4")
for R, c, d in ((1000, RED, None), (100, OCHRE, "8 4"), (12, GREEN, "3 3"), (1, BLUE, "10 3 2 3")):
    ts = [10 ** (2 + 5 * i / 60) for i in range(61)]
    fig.path([(X(t), Y(1 - exp(-R * t / 1e6))) for t in ts], c, 2.4, dash=d)
    t = 0.45 * 1e6 / R
    x = X(t)
    fig.text(x, Y(0.36) + 5, f"{R}", size=13, color=c, box=True)

# right: species-area relation
X2 = lambda h: 400 + 240 * h
fig.text(520, 22, "Loss predicted from area", weight="bold")
fig.line(400, 50, 400, 280)
fig.line(400, 280, 640, 280)
for f in (0, 0.25, 0.5, 0.75, 1):
    fig.line(395, Y(f), 400, Y(f))
    fig.text(391, Y(f) + 5, f"{100 * f:g}", size=13, anchor="end")
    fig.line(X2(f), 280, X2(f), 285)
    fig.text(X2(f), 302, f"{100 * f:g}", size=13)
fig.text(520, 328, "habitat lost (%)")
fig.text(358, 40, "species lost (%)", size=13, anchor="start")
hs = [1 - (1 - i / 60) ** 2 for i in range(61)]
for z, c, d in ((0.2, BLUE, "8 4"), (0.3, RED, None)):
    fig.path([(X2(h), Y(1 - (1 - h) ** z)) for h in hs], c, 2.4, dash=d)
y = Y(1 - 0.1 ** 0.3)
fig.line(X2(0.9), 280, X2(0.9), y, width=1.1, dash="2 4")
fig.line(400, y, X2(0.9), y, width=1.1, dash="2 4")
fig.circle(X2(0.9), y, 4.5, fill=RED, stroke=RED)
fig.text(X2(0.56), Y(0.31), "z = 0.30", size=13, color=RED)
fig.text(X2(0.66), Y(0.07), "z = 0.20", size=13, color=BLUE)
fig.save(__file__)
