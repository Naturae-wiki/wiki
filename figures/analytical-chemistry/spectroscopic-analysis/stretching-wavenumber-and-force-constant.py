"""Harmonic stretching wavenumber against force constant for the pairs C-H, C-D and C-C.

Used by content/analytical-chemistry/spectroscopic-analysis/infrared-spectroscopy.md
"""
import sys
from math import pi, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from chemistry import Svg, BLUE, RED, INK

C, U = 2.99792458e10, 1.66053907e-27  # cm/s, kg
MASS = {"C": 12.0, "H": 1.00782503, "D": 2.01410178}


def wavenumber(a, b, k):
    mu = MASS[a] * MASS[b] / (MASS[a] + MASS[b]) * U
    return sqrt(k / mu) / (2 * pi * C)


fig = Svg(660, 400, font=14)
X = lambda k: 80 + 520 * (k - 200) / 1600
Y = lambda n: 340 - 300 * (n - 500) / 3500
fig.line(80, 340, 610, 340)
fig.line(80, 340, 80, 35)
for k in range(200, 1801, 400):
    fig.line(X(k), 340, X(k), 345)
    fig.text(X(k), 362, str(k))
for n in range(1000, 4001, 1000):
    fig.line(75, Y(n), 80, Y(n))
    fig.text(70, Y(n) + 5, str(n), anchor="end")
fig.text(345, 388, "force constant k (N/m)")
fig.text(88, 24, "stretching wavenumber (cm^{−1})", anchor="start")
for a, b, top, color, dash in (("C", "H", 800, RED, None), ("C", "D", 800, INK, "7 4"), ("C", "C", 1800, BLUE, None)):
    ks = [200 + (top - 200) * i / 60 for i in range(61)]
    fig.path([(X(k), Y(wavenumber(a, b, k))) for k in ks], color, 2, dash)
fig.text(X(800) + 8, Y(wavenumber("C", "H", 800)) + 5, "carbon and hydrogen", color=RED, anchor="start")
fig.text(X(800) + 8, Y(wavenumber("C", "D", 800)) + 5, "carbon and deuterium", anchor="start")
fig.text(X(1230), Y(1480), "two carbon atoms", color=BLUE, anchor="start")
for a, b, k, s, dx, dy, anchor in (
        ("C", "H", 480, "C–H", -8, -8, "end"), ("C", "D", 480, "C–D", 6, 20, "start"),
        ("C", "C", 450, "C–C", 6, 20, "start"), ("C", "C", 950, "C=C", 0, -12, "middle"),
        ("C", "C", 1550, "C≡C", 0, -12, "middle")):
    x, y = X(k), Y(wavenumber(a, b, k))
    fig.circle(x, y, 4.5, fill=INK)
    fig.text(x + dx, y + dy, f"{s}  {wavenumber(a, b, k):.0f}", anchor=anchor)
fig.save(__file__)
