"""Nernst equation at 25 °C: voltage of a zinc-copper cell during discharge, and electrode potentials
of silver and copper against the logarithm of the ion concentration (ideal solutions).

Used by physical-chemistry/electrochemistry/nernst-equation.
"""
import sys
from math import log, log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

f = 8.314462618 * 298.15 / 96485.33212
E0 = 0.337 + 0.7618
fig = Svg(660, 380)

# left: E against fraction of copper ions consumed, both ions 1 mol/L at the start
X0, X1, Y0, Y1 = 66, 310, 318, 50
x = lambda v: X0 + v * (X1 - X0)
y = lambda e: Y0 - (e - 0.95) / 0.2 * (Y0 - Y1)
E = lambda v: E0 - f / 2 * log((1 + v) / (1 - v))
fig.text((X0 + X1) / 2, 24, "Zn | Zn^{2+} || Cu^{2+} | Cu during discharge", 14, weight="bold")
fig.path([(X0, Y1), (X0, Y0), (X1, Y0)], INK, 1.5)
for v in (0, 0.25, 0.5, 0.75, 1):
    fig.line(x(v), Y0, x(v), Y0 + 5)
    fig.text(x(v), Y0 + 20, f"{v:g}", 13)
for e in (0.95, 1.0, 1.05, 1.1, 1.15):
    fig.line(X0 - 5, y(e), X0, y(e))
    fig.text(X0 - 9, y(e) + 5, f"{e:.2f}", 13, anchor="end")
fig.text((X0 + X1) / 2, Y0 + 44, "fraction of Cu^{2+} consumed", 14)
fig.text(X0 + 8, Y1 + 4, "E_{cell} / V", 14, anchor="start", italic=True)
pts = [i / 50 for i in range(48)] + [0.95 + 0.05 * (1 - 10 ** (-k / 6)) for k in range(1, 17)]
fig.path([(x(v), y(E(v))) for v in pts], BLUE, 2.4)
for v in (0.5, 0.9):
    fig.circle(x(v), y(E(v)), 4, BLUE, BLUE)
    fig.text(x(v) - 4, y(E(v)) + 22, f"{E(v):.3f}", 13, BLUE, "end")
fig.line(X0, y(E0), X1, y(E0), INK, 1, "4 4")
fig.text(X1 - 4, y(E0) - 7, "E° = 1.099 V", 13, anchor="end")

# right: E against log c
X0r, X1r = 400, 640
xr = lambda v: X1r + v / 6 * (X1r - X0r)
yr = lambda e: Y0 - (e - 0.1) / 0.8 * (Y0 - Y1)
fig.text((X0r + X1r) / 2, 24, "Metal electrodes in their ions", 14, weight="bold")
fig.path([(X0r, Y1), (X0r, Y0), (X1r, Y0)], INK, 1.5)
for v in range(-6, 1):
    fig.line(xr(v), Y0, xr(v), Y0 + 5)
    if v % 2 == 0:
        fig.text(xr(v), Y0 + 20, f"{v}".replace("-", "−"), 13)
for e in (0.1, 0.3, 0.5, 0.7, 0.9):
    fig.line(X0r - 5, yr(e), X0r, yr(e))
    fig.text(X0r - 9, yr(e) + 5, f"{e:.1f}", 13, anchor="end")
fig.text((X0r + X1r) / 2, Y0 + 44, "log_{10}(c/c°)", 14)
fig.text(X0r + 8, Y1 + 4, "E / V", 14, anchor="start", italic=True)
for e0, n, color, dash, name in ((0.7996, 1, RED, None, "Ag^+/Ag"), (0.337, 2, BLUE, "8 4", "Cu^{2+}/Cu")):
    s = f * log(10) / n
    fig.line(xr(-6), yr(e0 - 6 * s), xr(0), yr(e0), color, 2.4, dash)
    dy = 48 if n == 1 else 34
    fig.text(xr(-1.9), yr(e0 - 1.9 * s) + dy, name, 14, color)
    fig.text(xr(-1.9), yr(e0 - 1.9 * s) + dy + 18, f"{1000 * s:.1f} mV per decade", 13, color)
fig.save(__file__)
