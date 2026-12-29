"""Clines across a contact zone, and the disadvantage of a rare tetraploid.

Left: frequency of an allele across a contact zone, dispersal sigma = 0.5 km per generation:
stable clines when heterozygotes have fitness 1 - s (s = 0.1 and s = 0.01), p = 1/(1 + exp(-4x/w)),
w = sqrt(8 sigma^2/s), and the cline without selection 1000 generations after contact.
Right: seed output of tetraploids relative to diploids, (a + (1-a)x) / (a + (1-a)(1-x)), against their
frequency x, for a selfed fraction a = 0 and a = 0.5.
Used by content/evolutionary-biology/speciation-and-phylogeny/speciation.md
"""
import sys
from math import erf, exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

SIGMA = 0.5
fig = Svg(660, 370, font=13)

# left panel
L, T, W, H, X = 55, 60, 265, 235, 30.0
px = lambda x: L + W * (x + X) / (2 * X)
py = lambda p: T + H * (1 - p)
fig.text(L - 40, 24, "Allele frequency across a contact zone", anchor="start", weight="bold")
fig.line(L, T, L, T + H)
fig.line(L, T + H, L + W, T + H)
for v in (0, 0.5, 1):
    fig.line(L - 4, py(v), L, py(v))
    fig.text(L - 8, py(v) + 4, f"{v:g}", anchor="end")
for v in (-30, -15, 0, 15, 30):
    fig.line(px(v), T + H, px(v), T + H + 4)
    fig.text(px(v), T + H + 19, f"{v}".replace("-", "\u2212"))
fig.text(L + W / 2, T + H + 40, "distance from the centre (km)")
xs = [-X + 2 * X * i / 80 for i in range(81)]
for s, col, dash in ((0.1, RED, None), (0.01, BLUE, "7 4")):
    w = sqrt(8 * SIGMA ** 2 / s)
    fig.path([(px(x), py(1 / (1 + exp(-4 * x / w)))) for x in xs], col, 2.2, dash)
sd = SIGMA * sqrt(1000)
fig.path([(px(x), py(0.5 * (1 + erf(x / sd / sqrt(2))))) for x in xs], GREEN, 2.2, "2 4")
for i, (lab, col, dash) in enumerate((("s = 0.1", RED, None), ("s = 0.01", BLUE, "7 4"),
                                      ("s = 0, after", GREEN, "2 4"))):
    y = T + 12 + 20 * i
    fig.line(L + 10, y, L + 36, y, col, 2.2, dash)
    fig.text(L + 42, y + 4, lab, anchor="start")
fig.text(L + 42, T + 71, "1000 gen.", anchor="start")

# right panel
L2, W2 = 400, 235
qx = lambda x: L2 + W2 * x
qy = lambda v: T + H * (1 - v / 2)
fig.text(L2 - 45, 24, "Seed output, tetraploid / diploid", anchor="start", weight="bold")
fig.line(L2, T, L2, T + H)
fig.line(L2, T + H, L2 + W2, T + H)
for v in (0, 0.5, 1, 1.5, 2):
    fig.line(L2 - 4, qy(v), L2, qy(v))
    fig.text(L2 - 8, qy(v) + 4, f"{v:g}", anchor="end")
for v in (0, 0.25, 0.5, 0.75, 1):
    fig.line(qx(v), T + H, qx(v), T + H + 4)
    fig.text(qx(v), T + H + 19, f"{v:g}")
fig.text(L2 + W2 / 2, T + H + 40, "frequency of tetraploids, x")
fig.line(L2, qy(1), L2 + W2, qy(1), INK, 1, "3 3")


def ratio(x, a):
    return (a + (1 - a) * x) / (a + (1 - a) * (1 - x))


for a, col, dash, end in ((0, RED, None, 2 / 3), (0.5, BLUE, "7 4", 1)):
    fig.path([(qx(end * i / 60), qy(ratio(end * i / 60, a))) for i in range(61)], col, 2.2, dash)
fig.circle(qx(0.5), qy(1), 4, fill=INK)
fig.text(qx(0.71), qy(1.12), "half selfed", anchor="start", color=BLUE)
fig.text(qx(0.33), qy(0.22), "no selfing", anchor="start", color=RED)
fig.text(qx(0.03), qy(1.06), "equal output", anchor="start")
fig.save(__file__)
