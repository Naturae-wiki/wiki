"""Left: energy of one mole of photons against wavelength, N_A h c / lambda, with three mean bond energies
(O=O 498, Cl-Cl 243, I-I 150 kJ/mol, Chemistry 2e table). Right: fraction of light absorbed, 1 - 10^(-A), and its
small-absorbance approximation A ln 10.

Used by content/physical-chemistry/photochemistry/photochemical-laws-and-quantum-yield.md
"""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

HCN = 6.62607015e-34 * 299792458 * 6.02214076e23 * 1e6  # kJ nm / mol
fig = Svg(660, 330)


def axes(x0, y0, w, h, xr, yr, xt, yt, xl, yl, title):
    def f(x, y):
        return x0 + w * (x - xr[0]) / (xr[1] - xr[0]), y0 - h * (y - yr[0]) / (yr[1] - yr[0])
    fig.line(x0, y0, x0 + w, y0)
    fig.line(x0, y0, x0, y0 - h)
    for t in xt:
        a = f(t, yr[0])[0]
        fig.line(a, y0, a, y0 + 5)
        fig.text(a, y0 + 20, str(t), 13)
    for t in yt:
        b = f(xr[0], t)[1]
        fig.line(x0 - 5, b, x0, b)
        fig.text(x0 - 8, b + 5, str(t), 13, anchor="end")
    fig.text(x0 + w / 2, y0 + 40, xl, 13)
    fig.raw(f'<text transform="translate({x0 - 42} {y0 - h / 2}) rotate(-90)" font-size="13" '
            f'text-anchor="middle" fill="{INK}">{yl}</text>')
    fig.text(x0 + w / 2, 22, title, 15, weight="bold")
    return f


p = axes(58, 275, 262, 230, (200, 900), (0, 600), range(200, 901, 100), range(0, 601, 100),
         "wavelength / nm", "energy / (kJ/mol)", "Energy of a mole of photons")
a, b = p(400, 0), p(700, 600)
fig.rect(a[0], b[1], b[0] - a[0], a[1] - b[1], fill="#efe6d2", stroke="none")
fig.text(*p(550, 565), "visible", 13)
fig.path([p(200 + 10 * i, HCN / (200 + 10 * i)) for i in range(71)], BLUE, 2.6)
for name, D in (("O=O", 498), ("Cl–Cl", 243), ("I–I", 150)):
    lam = HCN / D
    fig.line(*p(200, D), *p(lam, D), RED, 1.3, "5 4")
    fig.line(*p(lam, D), *p(lam, 0), RED, 1.3, "5 4")
    fig.circle(*p(lam, D), 4, fill=RED, stroke=RED)
    x, y = p(lam, D)
    end = name == "I–I"
    fig.text(x + (42 if end else 8), y - (12 if end else 7), f"{name}, {lam:.0f} nm", 13, RED, "end" if end else "start")

q = axes(400, 275, 240, 230, (0, 2), (0, 1), (0, 0.5, 1, 1.5, 2), (0, 0.2, 0.4, 0.6, 0.8, 1),
         "absorbance A", "fraction of light absorbed", "How much light is absorbed")
fig.path([q(i / 40, 1 - 10 ** (-i / 40)) for i in range(81)], BLUE, 2.6)
fig.path([q(0, 0), q(1 / log(10), 1)], OCHRE, 2, "7 4")
fig.line(*q(1, 0), *q(1, 0.9), INK, 1, "3 4")
fig.circle(*q(1, 0.9), 4, fill=BLUE, stroke=BLUE)
fig.text(*q(1.04, 0.81), "A = 1: 90%", 13, BLUE, "start")
fig.text(*q(0.45, 0.42), "1 − 10^{−A}", 14, BLUE, "start")
fig.text(*q(0.47, 0.98), "A ln 10", 14, OCHRE, "start")
fig.save(__file__)
