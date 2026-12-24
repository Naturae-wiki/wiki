"""One-dimensional crystal with three atoms: density summed from ten structure factors,
with the correct phases and with the same moduli but all phases set to zero.

Used by content/analytical-chemistry/spectroscopic-analysis/molecular-crystallography.md
"""
import sys
from cmath import exp as cexp
from math import cos, exp, pi
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from chemistry import Svg, BLUE, RED

A = 1.0  # cell edge, nm
S = 0.03  # width of the Gaussian atoms, nm
ATOMS = [("C", 6, 0.20), ("N", 7, 0.34), ("O", 8, 0.62)]
F = [sum(z * exp(-2 * (pi * h * S / A) ** 2) * cexp(-2j * pi * h * x) for _, z, x in ATOMS) for h in range(11)]


def density(x, right=True):
    total = abs(F[0])
    for h in range(1, 11):
        total += 2 * ((F[h] * cexp(2j * pi * h * x)).real if right else abs(F[h]) * cos(2 * pi * h * x))
    return total / A


fig = Svg(660, 330, font=14)
for x0, right, color, title in ((50, True, BLUE, "correct moduli, correct phases"),
                                (370, False, RED, "correct moduli, all phases zero")):
    w, base = 260, 260
    X = lambda x: x0 + w * x
    Y = lambda r: base - 190 * r / 270
    fig.line(x0, base, x0 + w, base)
    fig.line(x0, base, x0, 50, width=1.2)
    fig.text(x0 + w / 2, 25, title, weight="bold")
    for t in (0, 0.5, 1):
        fig.line(X(t), base, X(t), base + 5)
        fig.text(X(t), base + 21, f"{t:g}")
    for s, _, x in ATOMS:
        fig.line(X(x), base, X(x), 60 if not right else Y(density(x)), width=1, dash="3 4")
        if right:
            fig.text(X(x), Y(density(x)) - 9, s)
    fig.path([(X(i / 100), Y(density(i / 100, right))) for i in range(101)], color, 2)
    fig.text(x0 + w / 2, base + 45, "position x (fraction of the cell)")
fig.text(56, 60, "electron density", anchor="start", size=13)
fig.save(__file__)
