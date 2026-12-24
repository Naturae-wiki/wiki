"""Left: age distribution of an exponentially growing population, split into cell cycle phases.
Right: the DNA content histogram a flow cytometer would show for the same population.

Used by content/cell-biology/cell-division/cell-cycle.md
Run: python3 figures/cell-biology/cell-division/cell-age-and-dna-content.py
"""
import sys
from math import exp, log, log2, pi, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

T = 22.0                                        # cycle time, h
FRACTIONS = [0.52, 0.33, 0.12, 0.03]            # G1, S, G2, M: fractions of cells observed
after = [sum(FRACTIONS[i:]) for i in range(5)]  # fraction of cells at or beyond the start of each phase
starts = [T - T * log2(1 + f) for f in after]   # phase boundaries, h
k = log(2) / T


def n(a):
    return 2 * k * exp(-k * a)                  # age density, per h


fig = Svg(660, 330, font=13)
# left panel
X0, Y0, W, H = 60, 270, 270, 200
px = lambda a: X0 + W * a / T
py = lambda v: Y0 - H * v / 0.07
fills = ["#dbe6ee", "#f0dcb8", "#dfe8d3", "#e3b9b0"]
for i in range(4):
    a, b = starts[i], starts[i + 1]
    top = [(px(a + (b - a) * j / 14), py(n(a + (b - a) * j / 14))) for j in range(15)]
    fig.path([(px(a), Y0)] + top + [(px(b), Y0)], fill=fills[i], width=1.2, close=True)
for name, i in (("G_1", 0), ("S", 1), ("G_2", 2)):
    c = (starts[i] + starts[i + 1]) / 2
    fig.text(px(c), 232, name, size=15, weight="bold")
    fig.text(px(c), 252, f"{100 * FRACTIONS[i]:.0f}%")
fig.text(px(21.2), 130, "M 3%", weight="bold")
fig.line(px(21.5), 137, px(21.5), py(n(21.5)) - 3)
fig.line(X0, Y0, X0, 62)
fig.line(X0, Y0, X0 + W, Y0)
for v in (0, 0.02, 0.04, 0.06):
    fig.line(X0 - 5, py(v), X0, py(v))
    fig.text(X0 - 8, py(v) + 4, f"{v:g}", anchor="end")
for a in (0, 5, 10, 15, 20):
    fig.line(px(a), Y0, px(a), Y0 + 5)
    fig.text(px(a), Y0 + 20, str(a))
fig.text(X0 + W / 2, 312, "age since birth, h")
fig.text(12, 48, "share of cells per hour of age", anchor="start")
fig.text(12, 22, "Young cells are the most numerous", anchor="start", weight="bold", size=14)

# right panel: DNA content, smeared by a 5% measurement spread
CV = 0.05
gauss = lambda x, m: exp(-0.5 * ((x - m) / (CV * m)) ** 2) / (CV * m * sqrt(2 * pi))
s0, s1 = starts[1], starts[2]
STEPS = 200


def parts(x):
    s = sum(n(s0 + (s1 - s0) * (j + .5) / STEPS) * gauss(x, 1 + (j + .5) / STEPS)
            for j in range(STEPS)) * (s1 - s0) / STEPS
    return FRACTIONS[0] * gauss(x, 1), s, (FRACTIONS[2] + FRACTIONS[3]) * gauss(x, 2)


QX, QW = 390, 250
qx = lambda x: QX + QW * (x - 0.7) / 1.7
qy = lambda v: Y0 - H * v / 4.8
xs = [0.75 + 1.6 * i / 100 for i in range(101)]
vals = [parts(x) for x in xs]
fig.path([(qx(xs[0]), Y0)] + [(qx(x), qy(v[1])) for x, v in zip(xs, vals)] + [(qx(xs[-1]), Y0)],
         fill=fills[1], width=1, color=OCHRE, close=True)
fig.path([(qx(x), qy(sum(v))) for x, v in zip(xs, vals)], color=INK, width=2.2)
fig.line(QX, Y0, QX + QW, Y0)
for x in (1, 1.5, 2):
    fig.line(qx(x), Y0, qx(x), Y0 + 5)
    fig.text(qx(x), Y0 + 20, f"{x:g}")
fig.text(QX + QW / 2, 312, "DNA per cell, G_1 = 1")
fig.text(QX, 48, "number of cells", anchor="start")
fig.text(QX, 22, "What a flow cytometer sees", anchor="start", weight="bold", size=14)
fig.text(qx(1.13), 100, "G_1 (and G_0)", anchor="start", weight="bold")
fig.text(qx(1.5), 222, "S", size=15, weight="bold")
fig.text(qx(2), 190, "G_2 + M", weight="bold")
fig.save(__file__)
if __name__ == "__main__":
    print([round(s, 2) for s in starts], [round(starts[i + 1] - starts[i], 2) for i in range(4)])
