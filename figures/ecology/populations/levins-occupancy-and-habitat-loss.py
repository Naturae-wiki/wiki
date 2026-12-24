"""Levins metapopulation: equilibrium occupancy against habitat, and response to habitat loss.

dp/dt = c p (h - p) - e p, p and h as fractions of the original patches, e = -ln(0.85), c = e/0.6.
Left: p* = h - e/c. Right: p(t) after random loss of 25% and 45% of the patches at time 0.
Used by content/ecology/populations/metapopulations.md
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

e = -log(0.85)
c = e / 0.6


def occ(h, t):
    r, p0 = c * h - e, 0.4 * h
    return r * p0 / (c * p0 + (r - c * p0) * exp(-r * t))


if __name__ == "__main__":
    f = Svg(660, 350, font=13)
    X = lambda h: 55 + 235 * h
    Y = lambda p: 295 - 230 * p
    f.text(172, 28, "Steady state", 14, weight="bold")
    f.line(X(0), 60, X(0), Y(0)); f.line(X(0), Y(0), X(1), Y(0))
    f.line(X(0), Y(0), X(1), Y(1), INK, 1.5, "6 4")
    f.path([(X(0), Y(0)), (X(0.6), Y(0)), (X(1), Y(0.4))], BLUE, 3)
    f.arrow(X(0.8), Y(0.23), X(0.8), Y(0.77), RED, both=True)
    f.text(X(0.8) - 6, Y(0.5) - 5, "e/c", color=RED, anchor="end")
    f.text(X(0.8) + 6, Y(0.5) - 5, "empty", color=RED, anchor="start")
    f.text(X(0.42), Y(0.62), "suitable, h", anchor="end")
    f.text(X(0.57), Y(0.08), "occupied, p*", color=BLUE, anchor="end")
    for v in (0, 0.5, 1):
        f.text(X(v), 312, f"{v:g}"); f.text(X(0) - 7, Y(v) + 4, f"{v:g}", anchor="end")
    f.text(X(0.6) + 12, 312, "0.6", color=RED)
    f.text(172, 334, "suitable patches h")
    X2 = lambda t: 385 + 1.75 * t
    Y2 = lambda p: 295 - 500 * p
    f.text(485, 28, "After habitat loss at time 0", 14, weight="bold")
    f.line(X2(0), 60, X2(0), Y2(0)); f.line(X2(0), Y2(0), X2(120), Y2(0))
    f.line(X2(0), Y2(0.4), X2(120), Y2(0.4), INK, 2)
    for h, col, d in ((0.75, BLUE, None), (0.55, RED, "7 4")):
        f.path([(X2(t), Y2(occ(h, t))) for t in range(0, 121, 2)], col, 2.5, d)
    f.text(X2(118), Y2(0.4) - 8, "no loss", anchor="end")
    f.text(X2(118), Y2(0.15) - 12, "25% lost", color=BLUE, anchor="end")
    f.text(X2(118), Y2(0.06) - 4, "45% lost", color=RED, anchor="end")
    for v in (0, 0.2, 0.4):
        f.text(X2(0) - 7, Y2(v) + 4, f"{v:g}", anchor="end")
    for t in (0, 40, 80, 120):
        f.text(X2(t), 312, str(t))
    f.text(490, 334, "time (years)")
    f.text(X2(0) - 5, 50, "occupied fraction p", anchor="start")
    f.save(__file__)
