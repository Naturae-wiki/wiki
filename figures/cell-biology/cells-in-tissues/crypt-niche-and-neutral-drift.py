"""The stem cell niche of an intestinal crypt, and computed neutral drift of its stem cells.
Used by content/cell-biology/cells-in-tissues/stem-cells.md.

Model: 14 equal stem cells on a ring. Each is replaced at rate 0.4 per day by the daughter of a neighbour
chosen at random. Plotted: number of founder clones left, in two single crypts and averaged over 4000.
"""
import random
import sys
from math import pi, cos, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

N, LAM, TMAX = 14, 0.4, 180


def crypt(rng):
    """Event times and number of clones after each; also the final clone and its time of fixation."""
    c, t, out = list(range(N)), 0.0, [(0.0, N)]
    while len(set(c)) > 1:
        t += rng.expovariate(N * LAM)
        i = rng.randrange(N)
        c[i] = c[(i + rng.choice((-1, 1))) % N]
        k = len(set(c))
        if k != out[-1][1]:
            out.append((t, k))
    return out, c[0], t


rng = random.Random(3)
runs = [crypt(rng) for _ in range(4000)]
fix = sorted(r[2] for r in runs)
wins = sum(r[1] == 0 for r in runs) / len(runs)
mean = sum(fix) / len(fix)
print("P(clone 0 wins)", wins, "expected", 1 / N)
print("mean time to one clone", mean, "median", fix[2000], "5-95%", fix[200], fix[3800],
      "formula", (N * N - 1) / (6 * LAM))


def left(r, t):
    return [k for s, k in r[0] if s <= t][-1]


avg = [(t, sum(left(r, t) for r in runs) / len(runs)) for t in range(0, TMAX + 1, 3)]
print([(t, round(a, 2)) for t, a in avg if t in (3, 9, 30, 60, 90, 120, 180)],
      "single clone by 60, 120:", sum(x <= 60 for x in fix) / 4000, sum(x <= 120 for x in fix) / 4000)

f = Svg(660, 400, 13)
f.text(150, 22, "The niche at the base of a crypt", 15, weight="bold")
f.text(490, 22, "Founder clones left in a crypt", 15, weight="bold")
# crypt: two walls and a round base of cells
cx, cy, R, r = 108, 300, 48, 11.5
cells = []
for i in range(6):                         # walls, from the top down
    y = 86 + 34 * i
    cells += [(cx - R, y, i), (cx + R, y, i)]
for x, y, i in cells:
    f.circle(x, y, r, fill="#fbf8f2" if i < 2 else "#dfe8d6")
for j in range(7):                         # base: stem cells and Paneth cells alternate
    a = pi + 0.12 - (pi + 0.24) * j / 6
    x, y = cx + R * cos(a) * 1.0, cy - 6 + R * sin(a)
    if j % 2 == 0:
        f.circle(x, y, r, fill="#8C3B2E")
    else:
        f.rect(x - 10, y - 10, 20, 20, fill="#e7cf9f")
for yy, s, c in ((108, "differentiating", INK), (212, "transit-amplifying", GREEN), (212 + 17, "4-5 divisions", GREEN)):
    f.text(175, yy, s, color=c, anchor="start")
f.circle(186, 300, 7, fill="#8C3B2E")
f.text(199, 305, "stem cell", color=RED, anchor="start")
f.rect(179, 319, 14, 14, fill="#e7cf9f")
f.text(199, 331, "Paneth cell", color=OCHRE, anchor="start")
f.arrow(28, 230, 28, 96)
f.text(28, 86, "BMP")
f.arrow(28, 240, 28, 330)
f.text(28, 348, "Wnt")
f.arrow(cx, 235, cx, 120, BLUE)
f.text(cx, 62, "to the villus", color=BLUE)
f.text(150, 380, "signals rise towards the arrow heads")

X0, X1, Y0, Y1 = 370, 640, 340, 50
px = lambda t: X0 + (X1 - X0) * t / TMAX
py = lambda k: Y0 - (Y0 - Y1) * k / 14
f.line(X0, Y0, X1, Y0)
f.line(X0, Y0, X0, Y1)
for t in range(0, TMAX + 1, 30):
    f.line(px(t), Y0, px(t), Y0 + 5)
    f.text(px(t), Y0 + 20, str(t))
for k in (1, 5, 10, 14):
    f.line(X0 - 5, py(k), X0, py(k))
    f.text(X0 - 9, py(k) + 4, str(k), anchor="end")
f.text((X0 + X1) / 2, 380, "days")


def steps(run):
    pts = []
    for (t, k), nxt in zip(run[0], run[0][1:] + [(TMAX, 1)]):
        pts += [(px(t), py(k)), (px(min(nxt[0], TMAX)), py(k))]
    return pts


fast = next(x for x in runs if 45 < x[2] < 50)
slow = next(x for x in runs if 125 < x[2] < 130)
print("single crypts end at", fast[2], slow[2])
f.path(steps(fast), BLUE, 1.8)
f.path(steps(slow), OCHRE, 1.8, "6 3")
f.path([(px(t), py(a)) for t, a in avg], INK, 2.8)
f.text(440, 100, "thick: mean of 4000 crypts", anchor="start")
f.text(440, 122, "thin: a crypt that is fast", color=BLUE, anchor="start")
f.text(440, 144, "dashed: a crypt that is slow", color=OCHRE, anchor="start")
f.text(500, 290, "one clone remains", anchor="start")
f.arrow(560, 296, 560, py(1) - 5)
f.save(__file__)
