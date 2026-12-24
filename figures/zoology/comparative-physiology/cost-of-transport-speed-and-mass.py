"""Cost of transport from simple models: against speed (4 kg swimmer, 0.3 kg bird) and against body mass.
Used by content/zoology/comparative-physiology/animal-locomotion.md."""
import sys
from math import log10, pi
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

ETA = 0.2


def swim(m):
    b, k = 3.4 * m ** 0.75, 0.5 * 1000 * 0.004 * 0.1 * m ** (2 / 3) / ETA
    v = (b / (2 * k)) ** (1 / 3)
    return (lambda u: (b + k * u ** 3) / (u * m)), v


def fly(m):
    s = (m / 0.3) ** (2 / 3)
    b = (m * 9.81) ** 2 / (2 * 1.2 * pi * 0.6 ** 2 / 4 * s) / ETA
    k = 0.5 * 1.2 * 0.003 * s / ETA
    return (lambda u: (b / u + k * u ** 3) / (u * m)), (b / k) ** 0.25


def run(m):
    return 10 * m ** (-1 / 3)


f = Svg(660, 340, 13)
# left panel
X = lambda v: 55 + v / 16 * 235
Y = lambda c: 285 - c / 12 * 230
f.text(172, 22, "Cost against speed", 14, weight="bold")
f.line(55, 285, 290, 285); f.line(55, 285, 55, 50)
for v in (0, 4, 8, 12, 16):
    f.line(X(v), 285, X(v), 290); f.text(X(v), 304, str(v))
for c in (0, 4, 8, 12):
    f.line(50, Y(c), 55, Y(c)); f.text(46, Y(c) + 4, str(c), anchor="end")
f.text(172, 326, "speed (m/s)")
f.text(60, 44, "J/(kg m)", anchor="start")
for (g, v0), col, dash, hi in ((swim(4), BLUE, None, 4), (fly(0.3), RED, "7 4", 16)):
    pts = [(X(u), Y(g(u))) for u in (0.05 * i * hi / 4 for i in range(1, 81)) if g(u) <= 12]
    f.path(pts, col, 2.2, dash)
    f.circle(X(v0), Y(g(v0)), 4, fill=col, stroke=col)
f.text(97, 262, "swimmer, 4 kg", color=BLUE, anchor="start")
f.text(170, 140, "bird, 0.3 kg", color=RED, anchor="start")
# right panel
X = lambda m: 385 + (log10(m) + 2) / 5 * 250
Y = lambda c: 285 - log10(c) / 2 * 230
f.text(510, 22, "Lowest cost against mass", 14, weight="bold")
f.line(385, 285, 635, 285); f.line(385, 285, 385, 50)
for e, s in ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")):
    f.line(X(10 ** e), 285, X(10 ** e), 290); f.text(X(10 ** e), 304, s)
for c in (1, 10, 100):
    f.line(380, Y(c), 385, Y(c)); f.text(376, Y(c) + 4, str(c), anchor="end")
f.text(510, 326, "body mass (kg)")
f.text(390, 44, "J/(kg m)", anchor="start")
f.path([(X(.01), Y(run(.01))), (X(1000), Y(run(1000)))], OCHRE, 2.2, "2 4")
s = lambda m: swim(m)[0](swim(m)[1])
f.path([(X(1), Y(s(1))), (X(100), Y(s(100)))], BLUE, 2.2)
b = lambda m: fly(m)[0](fly(m)[1])
f.path([(X(.01), Y(b(.01))), (X(10), Y(b(10)))], RED, 2.2, "7 4")
f.text(465, 128, "running, slope -1/3", color=OCHRE, anchor="start")
f.text(393, 222, "flight, slope 0", color=RED, anchor="start")
f.text(500, 266, "swimming", color=BLUE, anchor="end")
f.save(__file__)
if __name__ == "__main__":
    for m in (4, 0.4, 40): print("swim", m, swim(m)[1], s(m))
    print("swim exponent", log10(s(100) / s(1)) / 2, "v", log10(swim(100)[1] / swim(1)[1]) / 2)
    for m in (.3, 3): print("fly", m, fly(m)[1], b(m), fly(m)[1] / 3 ** .25)
    print("run", [run(m) for m in (.02, .3, 4, 70, 500)])
    print("Fr", [(L, (.5 * 9.81 * L) ** .5, (9.81 * L) ** .5) for L in (.03, .9, 2)], 10 ** (2 / 3))
