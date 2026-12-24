"""Molar solubility of CaF2 at 25 °C: (left) against the concentration of an added common ion,
(right) against pH. Exact roots of the equilibrium equations, no activity corrections.

Used by general-chemistry/equilibrium-acids-and-bases/solubility-equilibria.
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

KSP, KA = 4.0e-11, 6.4e-4  # CaF2 and HF, OpenStax Chemistry 2e tables
S0 = (KSP / 4) ** (1 / 3)


def root(f):
    lo, hi = 1e-14, 1.0
    for _ in range(200):
        mid = (lo * hi) ** 0.5
        lo, hi = (lo, mid) if f(mid) > 0 else (mid, hi)
    return mid


def with_fluoride(c):
    return root(lambda s: s * (c + 2 * s) ** 2 - KSP)


def with_calcium(c):
    return root(lambda s: (c + s) * (2 * s) ** 2 - KSP)


def at_ph(ph):
    a = KA / (KA + 10 ** -ph)  # fraction of dissolved fluoride present as F-
    return (KSP / (4 * a * a)) ** (1 / 3)


fig = Svg(660, 370)
Y = lambda s: 60 + 240 * (-2 - log10(s)) / 7

Xl = lambda c: 70 + 230 * (log10(c) + 5) / 4
Xr = lambda ph: 400 + 230 * (ph - 1) / 6
for x0 in (70, 400):
    for e in range(-9, -1):
        y = Y(10 ** e)
        fig.line(x0, y, x0 + 230, y, "#ddd6c8", 1)
        fig.text(x0 - 7, y + 5, f"10^{{{e}}}".replace("-", "−"), 13, anchor="end")
    fig.line(x0, Y(1e-9), x0 + 230, Y(1e-9))
    fig.line(x0, Y(1e-9), x0, Y(1e-2))
for e in range(-5, 0):
    fig.line(Xl(10 ** e), 300, Xl(10 ** e), 305)
    fig.text(Xl(10 ** e), 321, f"10^{{{e}}}".replace("-", "−"), 13)
for p in range(1, 8):
    fig.line(Xr(p), 300, Xr(p), 305)
    fig.text(Xr(p), 321, str(p), 13)
C = [10 ** (-5 + 4 * i / 60) for i in range(61)]
fig.line(70, Y(S0), 300, Y(S0), INK, 1.2, "2 4")
fig.path([(Xl(c), Y(with_calcium(c))) for c in C], BLUE, 2.4, "9 4")
fig.path([(Xl(c), Y(with_fluoride(c))) for c in C], RED, 2.4)
P = [1 + 6 * i / 60 for i in range(61)]
fig.line(400, Y(S0), 630, Y(S0), INK, 1.2, "2 4")
fig.path([(Xr(p), Y(at_ph(p))) for p in P], RED, 2.4)
fig.text(185, 26, "added common ion", 15, weight="bold")
fig.text(515, 26, "acid", 15, weight="bold")
fig.text(8, 48, "solubility / (mol/L)", 13, anchor="start")
fig.text(338, 48, "solubility / (mol/L)", 13, anchor="start")
fig.text(185, 348, "concentration of added ion / (mol/L)", 13)
fig.text(515, 348, "pH", 13)
fig.text(293, Y(S0) - 7, "pure water", 13, anchor="end", box=True)
fig.text(623, Y(S0) + 18, "without protonation of F^−", 13, anchor="end", box=True)
fig.text(298, Y(2.7e-6), "added Ca^{2+}", 13, BLUE, "end")
fig.text(190, Y(2.5e-8), "added F^−", 13, RED, "end", box=True)
fig.save(__file__)
print(S0, with_fluoride(.01), with_calcium(.01), at_ph(3), at_ph(1))
