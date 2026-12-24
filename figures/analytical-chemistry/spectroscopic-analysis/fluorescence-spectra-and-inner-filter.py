"""Left: model excitation and emission spectra (Gaussian in wavenumber, sigma 1500 cm^-1, maxima 350 and 450 nm) and
the Rayleigh (350 nm) and water Raman (shift 3400 cm^-1, 397 nm) scatter of the exciting light; heights of the scatter
lines are arbitrary.
Right: fluorescence against absorbance A at the exciting wavelength, in units of K Phi q0: straight line A ln 10,
light absorbed in the whole cell 1 - 10^(-A), and signal from a strip at the centre of the cell, A ln 10 10^(-A/2).

Used by content/analytical-chemistry/spectroscopic-analysis/fluorescence-spectroscopy.md
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 335)


def ylabel(x, s):
    fig.raw(f'<text transform="translate({x} 165) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">{s}</text>')


x0, y0, w, h = 45, 280, 265, 225
fig.text(178, 22, "Two spectra of one dye", 15, weight="bold")


def f(v, a):
    return x0 + w * (v - 300) / 250, y0 - h * a / 1.25


fig.line(x0, y0, x0 + w, y0)
fig.line(x0, y0, x0, y0 - h)
for v in range(300, 551, 50):
    fig.line(f(v, 0)[0], y0, f(v, 0)[0], y0 + 5)
    fig.text(f(v, 0)[0], y0 + 20, str(v), 13)
fig.text(x0 + w / 2, y0 + 40, "wavelength / nm", 13)
ylabel(30, "relative intensity")
V = [300 + 3 * i for i in range(84)]
for top, col, dash, name in ((350, BLUE, "8 4", "excitation"), (450, RED, None, "emission")):
    fig.path([f(v, exp(-((1e7 / v - 1e7 / top) / 1500) ** 2 / 2)) for v in V if v <= 549], col, 2.5, dash)
    fig.text(*f(top + (0 if top == 350 else 8), 1.04), name, 13, col)
raman = 1e7 / (1e7 / 350 - 3400)
fig.line(*f(350, 0), *f(350, 0.72), INK, 3)
fig.line(*f(raman, 0), *f(raman, 0.16), INK, 3)
fig.text(*f(354, 0.62), "Rayleigh", 13, INK, "start", box=True)
fig.text(*f(raman, 0.2), "Raman", 13, INK, box=True)

x1, w1 = 395, 240
fig.text(515, 22, "Signal against absorbance", 15, weight="bold")


def g(a, s):
    return x1 + w1 * a / 2, y0 - h * s / 1.25


fig.line(x1, y0, x1 + w1, y0)
fig.line(x1, y0, x1, y0 - h)
for a in (0, 0.5, 1, 1.5, 2):
    fig.line(g(a, 0)[0], y0, g(a, 0)[0], y0 + 5)
    fig.text(g(a, 0)[0], y0 + 20, str(a), 13)
for s in (0, 0.25, 0.5, 0.75, 1, 1.25):
    fig.line(x1 - 5, g(0, s)[1], x1, g(0, s)[1])
    fig.text(x1 - 8, g(0, s)[1] + 5, str(s), 13, anchor="end")
fig.text(x1 + w1 / 2, y0 + 40, "absorbance at exciting wavelength", 13)
ylabel(348, "fluorescence / (KΦq₀)")
K = log(10)
fig.path([g(0, 0), g(1.25 / K, 1.25)], INK, 1.8, "3 4")
A = [i / 40 for i in range(81)]
fig.path([g(a, 1 - 10 ** -a) for a in A], BLUE, 2.4, "8 4")
fig.path([g(a, a * K * 10 ** (-a / 2)) for a in A], RED, 2.6)
fig.text(*g(0.58, 1.17), "straight line", 13, INK, "start")
fig.text(*g(1.98, 0.88), "whole cell", 13, BLUE, "end")
fig.text(*g(1.98, 0.36), "centre of cell", 13, RED, "end")
fig.save(__file__)
