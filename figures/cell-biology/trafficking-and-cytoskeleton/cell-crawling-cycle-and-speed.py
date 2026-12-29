"""Left: the crawling cycle in side view (protrusion, adhesion, contraction with release of the rear).
Right: computed crawling speed against adhesion strength s, the smaller of the front speed
v_p - T/(s*zf) and the rear speed T/(s*zr), for a firm front with a loose rear and for equal grips.
v_p = 10 um/min, T = 5 nN, friction in nN min/um.
Used by cell-biology/trafficking-and-cytoskeleton/cell-crawling.
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

VP, T = 10.0, 5.0


def front(s, zf):
    return VP - T / (s * zf)


def rear(s, zr):
    return T / (s * zr)


fig = Svg(660, 400, font=13)


def cell(y, back, tip, old, new, dashed_back=None):
    """Side view: thin sheet towards tip, hump over the body; y is the ground."""
    n, pts = 44, []
    for i in range(n + 1):
        x = back + (tip - back) * i / n
        ends = min(1, (x - back) / 8, (tip - x) / 4)
        pts.append((x, y - 4 - max(0, ends) * (6 + 32 * exp(-((x - back - 48) / 26) ** 2))))
    fig.path(pts, INK, 1.8, fill="#efe9df", close=True)
    fig.circle(back + 48, y - 21, 9, fill="#cfc6b8")
    fig.line(20, y, 318, y, INK, 1.4)
    for x in old:
        fig.rect(x - 4, y - 7, 8, 7, fill=GREEN, stroke=GREEN)
    for x in new:
        fig.rect(x - 4, y - 7, 8, 7, fill="#ffffff", stroke=GREEN, width=2)


fig.text(170, 22, "The cycle, seen from the side", size=14, weight="bold")
fig.text(20, 50, "1  Protrusion: actin pushes the front", anchor="start")
cell(120, 40, 215, (60, 170), ())
fig.arrow(222, 110, 262, 110, RED, 2.2)
fig.text(20, 160, "2  Adhesion: new grip under the sheet", anchor="start")
cell(230, 40, 255, (60, 170), (232,))
fig.text(20, 270, "3  Contraction: the rear lets go", anchor="start")
cell(340, 80, 255, (170, 232), ())
fig.arrow(44, 326, 76, 326, BLUE, 2.2)
for a, b in ((104, 144), (166, 254), (276, 356)):
    fig.line(170, a, 170, b, INK, 1, "2 4")
fig.text(170, 370, "the same grip stays at the same place")

X0, BASE, W, H = 395, 310, 240, 240
fig.text(X0 + W / 2, 22, "Speed and grip", size=14, weight="bold")
fig.line(X0, BASE, X0 + W, BASE)
fig.line(X0, BASE, X0, BASE - H - 8)
for s in range(0, 9, 2):
    x = X0 + s * W / 8
    fig.line(x, BASE, x, BASE + 5)
    fig.text(x, BASE + 20, str(s))
for v in range(0, 11, 2):
    y = BASE - v * H / 10
    fig.line(X0 - 5, y, X0, y)
    fig.text(X0 - 9, y + 4, str(v), anchor="end")
fig.text(X0 + W / 2, BASE + 42, "adhesion strength s (relative)")
fig.text(X0 - 28, 50, "speed (µm/min)", anchor="start")
for zf, zr, col, dash in ((1, 0.25, BLUE, None), (0.625, 0.625, RED, "6 4")):
    s0 = T / (VP * zf)
    speak = T * (1 / zf + 1 / zr) / VP
    ss = [s0 + (speak - s0) * i / 30 for i in range(31)] + [speak + (8 - speak) * i / 45 for i in range(1, 46)]
    fig.path([(X0 + s * W / 8, BASE - min(front(s, zf), rear(s, zr)) * H / 10) for s in ss], col, 2.3, dash)
    fig.circle(X0 + speak * W / 8, BASE - front(speak, zf) * H / 10, 4, fill=col, stroke=col)
fig.text(X0 + 98, 105, "firm front, loose rear", color=BLUE, anchor="start")
fig.text(X0 + 80, 231, "equal grips", color=RED, anchor="start")
fig.text(X0 + W / 2, 384, "front slips  ←  peak  →  rear stuck")
fig.save(__file__)
if __name__ == "__main__":
    for zf, zr in ((1, .25), (.625, .625)):
        print(zf, zr, [(s, round(front(s, zf), 2), round(rear(s, zr), 2)) for s in (.5, 1, 1.6, 2.5, 5)])
