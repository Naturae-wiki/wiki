"""Left: a moss shoot with its sporophyte. Right: water left in moss tissue against time in drying air.

Drying model: store W (mm of water) lost at a constant rate E (mm/day), so the fraction left is 1 - E t / W.
Used by content/botany/plant-reproduction-and-diversity/bryophytes.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 400)
# moss: gametophyte (single outline, green-brown fill), sporophyte above
fig.text(150, 22, "One moss, two generations", 15, weight="bold")
S = 90
fig.line(20, 352, 190, 352, width=1.2)
for dx in (-22, -9, 8, 21):
    fig.path([(S, 338), (S + dx * .6, 356), (S + dx, 374)], RED, 1.3)
fig.line(S, 340, S, 205, RED, 4)
for k in range(8):
    y = 330 - 14 * k
    for s in (-1, 1):
        fig.path([(S, y), (S + s * 20, y - 15), (S + s * 36, y - 17), (S + s * 20, y - 6)], RED, 1.3, fill="#f3e1dc", close=True)
fig.line(S, 205, S, 108, BLUE, 2.6)
fig.path([(S - 5, 108), (S - 12, 92), (S - 11, 74), (S - 6, 64), (S + 6, 64), (S + 11, 74), (S + 12, 92), (S + 5, 108)], BLUE, 2, fill="#e3ebf0", close=True)
fig.path([(S - 6, 64), (S, 50), (S + 6, 64)], BLUE, 2, fill="#e3ebf0", close=True)
for y, x, lab in ((57, 6, "lid (operculum)"), (86, 13, "capsule: meiosis"), (140, 3, "seta (stalk)"), (204, 3, "foot, in the shoot"), (264, 36, "leaf, one cell thick"), (366, 24, "rhizoids")):
    fig.line(S + x + 2, y, 146, y, width=1)
    fig.text(150, y + 4.5, lab, 13, anchor="start")
fig.text(150, 112, "SPOROPHYTE, 2n", 13, BLUE, "start", "bold")
fig.text(150, 290, "GAMETOPHYTE, n", 13, RED, "start", "bold")

# graph
X0, X1, Y0, Y1 = 350, 642, 320, 60
E = 2.0  # mm/day
fig.text((X0 + X1) / 2, 22, "Water left in drying air", 15, weight="bold")
lx = lambda t: X0 + (X1 - X0) * log10(t) / 4  # minutes, 1 to 10^4
fy = lambda f: Y0 + (Y1 - Y0) * f
fig.line(X0, Y0, X1, Y0); fig.line(X0, Y0, X0, Y1 - 8)
for t, lab in ((1, "1 min"), (10, "10 min"), (60, "1 h"), (1440, "1 d"), (10000, "7 d")):
    fig.line(lx(t), Y0, lx(t), Y0 + 5); fig.text(lx(t), Y0 + 21, lab, 13)
for f in (0, .5, 1):
    fig.line(X0 - 5, fy(f), X0, fy(f)); fig.text(X0 - 9, fy(f) + 4.5, f"{f:g}", 13, anchor="end")
for W, rate, col, dash in ((0.010, E, RED, None), (0.010, E / 100, INK, "3 4"), (4.0, E, BLUE, "9 4")):
    tau = W / rate * 1440
    ts = [10 ** (log10(tau) * k / 80) for k in range(81)]
    fig.path([(lx(t), fy(max(0, 1 - t / tau))) for t in ts], col, 2.4, dash)
    print(W, rate, tau, "min")
fig.text(lx(7.2) + 4, 250, "bare leaf", 13, RED, "start")
fig.text(lx(720) - 40, 206, "same leaf,", 13, INK, "end")
fig.text(lx(720) - 40, 222, "with cuticle", 13, INK, "end")
fig.text(lx(2880) - 14, 118, "cushion", 13, BLUE, "start")
fig.text((X0 + X1) / 2, 362, "time (logarithmic scale)", 13)
fig.text((X0 + X1) / 2, 384, "vertical axis: fraction of the water left", 13)
fig.save(__file__)
