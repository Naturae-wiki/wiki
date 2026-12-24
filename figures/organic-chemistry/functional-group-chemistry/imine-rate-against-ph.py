"""Relative rate of imine formation against pH in a steady-state model with an amine whose conjugate acid has pKa 6 and
a ratio k_r/k_2 = 1e-4 mol/L (illustrative): product of the free-amine fraction and of the fraction of adduct that loses water.
Used by organic-chemistry/functional-group-chemistry/acetals-and-imines."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

KA, KM = 1e-6, 1e-4
fig = Svg(660, 330)
X0, X1, Y0, Y1 = 70, 630, 270, 45


def px(ph):
    return X0 + (ph - 1) / 8 * (X1 - X0)


def py(f):
    return Y0 - f * (Y0 - Y1)


free = lambda h: KA / (KA + h)
dehyd = lambda h: h / (KM + h)
rate = lambda h: free(h) * dehyd(h)
top = rate((KA * KM) ** 0.5)
fig.line(X0, Y0, X1, Y0)
fig.line(X0, Y0, X0, Y1 - 8)
for ph in range(1, 10):
    fig.line(px(ph), Y0, px(ph), Y0 + 5)
    fig.text(px(ph), Y0 + 21, str(ph), 13)
for f in (0, 0.5, 1):
    fig.line(X0 - 5, py(f), X0, py(f))
    fig.text(X0 - 9, py(f) + 5, f"{f:g}", 13, anchor="end")
grid = [1 + 8 * i / 80 for i in range(81)]
fig.path([(px(p), py(free(10 ** -p))) for p in grid], GREEN, 1.8, "7 4")
fig.path([(px(p), py(dehyd(10 ** -p))) for p in grid], INK, 1.8, "2 4")
fig.path([(px(p), py(rate(10 ** -p) / top)) for p in grid], BLUE, 2.8)
fig.line(px(5), py(1), px(5), Y0, "#b9afa2", 1, "3 4")
fig.text(px(5), py(1) - 10, "rate, relative to its maximum", 13, BLUE)
fig.text(px(1) + 12, py(1) + 24, "share of adduct", 13, anchor="start")
fig.text(px(1) + 12, py(1) + 41, "that loses water", 13, anchor="start")
fig.text(px(9), py(1) + 24, "share of amine", 13, GREEN, "end")
fig.text(px(9), py(1) + 41, "not protonated", 13, GREEN, "end")
fig.text(px(5), 314, "pH", 14)
fig.save(__file__)
