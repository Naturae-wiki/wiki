"""Directional, stabilising and disruptive selection on a normal trait (mean 0, variance 1), with fitness
w = exp(b z + c z^2 / 2): trait densities before and after one round of selection, and the fitness curve.

Used by content/evolutionary-biology/mechanisms-of-evolution/modes-of-selection.md
"""
import sys
from math import exp, pi, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 370)
MODES = [("Directional", 0.5, 0.0), ("Stabilising", 0.0, -1.0), ("Disruptive", 0.0, 0.5)]
N = 70
Z = [-3.5 + 7 * i / N for i in range(N + 1)]
for k, (name, b, c) in enumerate(MODES):
    x0 = 15 + 218 * k
    x = lambda z: x0 + (z + 3.5) * 194 / 7
    v = 1 / (1 - c)
    m = b * v
    dens = lambda z, mu, var: exp(-(z - mu) ** 2 / (2 * var)) / sqrt(2 * pi * var)
    fig.text(x(0), 22, name, 15, weight="bold")
    w = [exp(b * z + c * z * z / 2) for z in Z]
    top = max(w)
    fig.path([(x(z), 120 - 70 * a / top) for z, a in zip(Z, w)], OCHRE, 2.4)
    fig.line(x(-3.5), 120, x(3.5), 120, INK, 1.2)
    fig.text(x(-3.4), 44, "fitness", 13, OCHRE, "start")
    fig.path([(x(z), 300 - 250 * dens(z, 0, 1)) for z in Z], BLUE, 2.2, dash="6 4")
    fig.path([(x(z), 300 - 250 * dens(z, m, v)) for z in Z], RED, 2.4)
    fig.line(x(-3.5), 300, x(3.5), 300, INK, 1.2)
    for t in (-2, 0, 2):
        fig.line(x(t), 300, x(t), 305, INK, 1.2)
        fig.text(x(t), 320, str(t).replace("-", "\u2212"), 13)
    fig.text(x(0), 145, f"mean {m:.1f}, variance {v:.1f}", 13, RED)
fig.text(330, 341, "trait value z (standard deviations before selection)", 13)
fig.line(180, 357, 215, 357, BLUE, 2.2, "6 4")
fig.text(222, 361, "before selection", 13, BLUE, "start")
fig.line(350, 357, 385, 357, RED, 2.4)
fig.text(392, 361, "after selection", 13, RED, "start")
fig.save(__file__)
