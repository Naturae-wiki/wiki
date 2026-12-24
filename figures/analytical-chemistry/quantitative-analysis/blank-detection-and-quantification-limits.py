"""Normal distributions of the signal for a blank, a sample at the detection limit and one at the
quantification limit, with the critical level and the two error areas.
Used by content/analytical-chemistry/quantitative-analysis/detection-limits-and-validation.md
"""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 330)
X = lambda z: 150 + 38 * z          # z: signal above the blank mean, in standard deviations
Y = lambda g: 250 - 165 * g
G = lambda z, m: exp(-(z - m) ** 2 / 2)
CRIT, LOD, LOQ = 1.645, 3.29, 10


def curve(m, color, dash=None):
    zs = [m - 3.4 + 6.8 * i / 70 for i in range(71)]
    fig.path([(X(z), Y(G(z, m))) for z in zs], color, 2.2, dash)


def area(lo, hi, m, color):
    zs = [lo + (hi - lo) * i / 25 for i in range(26)]
    fig.path([(X(lo), Y(0))] + [(X(z), Y(G(z, m))) for z in zs] + [(X(hi), Y(0))], color, 0.5, fill=color, close=True)


area(LOD - 3.4, CRIT, LOD, "#E3BE86")
area(CRIT, 3.4, 0, "#C98A80")
fig.line(20, Y(0), 645, Y(0))
curve(0, BLUE)
curve(LOD, OCHRE, "8 4")
curve(LOQ, GREEN, "2 4")
fig.line(X(CRIT), Y(0), X(CRIT), 48, RED, 1.8, "6 3")
fig.text(X(CRIT), 40, "critical level", 13, RED)
fig.text(X(-0.25), Y(1.06), "blank", 14, BLUE, "end")
fig.text(X(LOD + 0.35), Y(1.06), "detection limit", 14, OCHRE, "start")
fig.text(X(LOQ), Y(1.06), "quantification limit", 14, GREEN)
fig.text(X(5.35), 124, "missed (β = 5%)", 13, INK, "start")
fig.arrow(X(5.3), 120, X(1.25), Y(0.07), INK, 1.2)
fig.text(X(5.35), 158, "false alarm (α = 5%)", 13, INK, "start")
fig.arrow(X(5.3), 154, X(1.95), Y(0.05), INK, 1.2)
for z, s in ((0, "0"), (CRIT, "1.64"), (LOD, "3.29"), (LOQ, "10")):
    fig.line(X(z), Y(0), X(z), Y(0) + 6)
    fig.text(X(z), Y(0) + 22, s, 13)
fig.text(330, 308, "signal above the mean of the blank, in units of its standard deviation")
fig.save(__file__)
