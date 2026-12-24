"""Chromatograms of six n-alkanes (8 to 13 carbon atoms) computed from a model of ln k linear in 1/T:
top at constant 120 °C, bottom with a ramp of 10 K/min from 60 °C. Equal amounts, 10 000 plates, hold-up time 1 min.

Used by content/analytical-chemistry/separation-methods/gas-chromatography.md
"""
import sys
from math import exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

R, T0, PLATES = 8.314462618, 1.0, 1e4                 # T0: hold-up time in min


def k(n, temp):                                       # model: enthalpy 9 + 4n kJ/mol, constant −(9 + n/2)
    return exp((9.0 + 4.0 * n) * 1e3 / (R * temp) - (9.0 + 0.5 * n))


def programmed(n, start=333.15, ramp=10.0, dt=5e-4):
    x = t = 0.0
    while x < 1:
        x += dt / (T0 * (1 + k(n, start + ramp * t)))
        t += dt
    return t, T0 * (1 + k(n, start + ramp * t)) / sqrt(PLATES)


fig = Svg(660, 420)
X, W, TM = 45, 590, 26
sx = lambda t: X + W * t / TM
iso = [(n, T0 * (1 + k(n, 393.15)), T0 * (1 + k(n, 393.15)) / sqrt(PLATES)) for n in range(8, 14)]
prog = [(n, *programmed(n)) for n in range(8, 14)]
for title, peaks, base, col in (("Constant temperature, 120 °C", iso, 180, RED), ("Ramp from 60 °C, 10 K/min", prog, 365, BLUE)):
    fig.text(sx(16), base - 135, title, 15, weight="bold")
    fig.line(X, base, X + W, base)
    for t in range(0, 26, 5):
        fig.line(sx(t), base, sx(t), base + 5)
        fig.text(sx(t), base + 20, str(t), 13)
    for n, t, s in peaks:
        h = 2.0 / s                                   # equal areas
        fig.path([(sx(t + j * s / 4), base - h * exp(-(j / 4) ** 2 / 2)) for j in range(-14, 15)], col, 1.8)
        fig.text(sx(t), base - h - 8, f"C_{{{n}}}", 13)
fig.text(X + W / 2, 405, "retention time / min", 13)
fig.save(__file__)
