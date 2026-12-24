"""Left: pi-electron levels of chains with 1 to 4 conjugated C=C bonds in the Hueckel approximation,
E = alpha + 2 beta cos(k pi/(N+1)) with N carbons, and the gap between the highest filled and lowest empty level.
Right: spectra (1 cm cell) of two dyes X and Y, Gaussian bands chosen to give the coefficients of the worked example
at 430 and 540 nm, and of their mixture.

Used by content/analytical-chemistry/spectroscopic-analysis/uv-visible-spectroscopy.md
"""
import sys
from math import cos, exp, log, pi
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 350)
fig.text(165, 22, "Longer chain, smaller gap", 15, weight="bold")
for n in range(1, 5):
    x, N = 68 + 68 * (n - 1), 2 * n
    ys = [160 + 55 * 2 * cos(k * pi / (N + 1)) for k in range(1, N + 1)]  # filled levels (large cos) at the bottom
    for k, y in enumerate(ys):
        fig.line(x - 18, y, x + 18, y, BLUE if k < n else INK, 2.4 if k < n else 1.6, None if k < n else "4 3")
        if k < n:
            fig.circle(x - 9, y, 3, fill=BLUE, stroke=BLUE)
            fig.circle(x + 9, y, 3, fill=BLUE, stroke=BLUE)
    fig.arrow(x, ys[n - 1] - 3, x, ys[n] + 2, RED, 1.8)
    gap = 2 * (ys[n - 1] - ys[n]) / 110
    fig.text(x + 5, 164, f"{gap:.2f}", 13, RED, "start")
    fig.text(x, 295, str(n), 14)
fig.arrow(26, 270, 26, 46)
fig.raw(f'<text transform="translate(18 160) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">energy</text>')
fig.text(170, 318, "conjugated C=C bonds; gap in units of |β|", 13)
fig.text(170, 338, "solid: filled levels, dashed: empty levels", 13, BLUE)

x0, y0, w, h = 385, 275, 255, 220
WX, WY = 110 / (2 * log(5)) ** 0.5, 110 / (2 * log(4.5)) ** 0.5
CX, CY = 3.6775e-5, 3.4186e-5


def X(v):
    return CX * 1.5e4 * exp(-((v - 430) / WX) ** 2 / 2)


def Y(v):
    return CY * 9.0e3 * exp(-((v - 540) / WY) ** 2 / 2)


def f(v, a):
    return x0 + w * (v - 350) / 300, y0 - h * a / 0.8


fig.text(x0 + w / 2, 22, "Two dyes and their mixture", 15, weight="bold")
fig.line(x0, y0, x0 + w, y0)
fig.line(x0, y0, x0, y0 - h)
for v in range(350, 651, 50):
    fig.line(f(v, 0)[0], y0, f(v, 0)[0], y0 + 5)
    fig.text(f(v, 0)[0], y0 + 20, str(v), 13)
for a in (0, 0.2, 0.4, 0.6, 0.8):
    fig.line(x0 - 5, f(0, a)[1], x0, f(0, a)[1])
    fig.text(x0 - 8, f(0, a)[1] + 5, str(a), 13, anchor="end")
fig.text(x0 + w / 2, y0 + 40, "wavelength / nm", 13)
fig.raw(f'<text transform="translate({x0 - 38} {y0 - h / 2}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">absorbance</text>')
V = [350 + 5 * i for i in range(61)]
fig.path([f(v, X(v)) for v in V], BLUE, 2, "8 4")
fig.path([f(v, Y(v)) for v in V], OCHRE, 2, "2 4")
fig.path([f(v, X(v) + Y(v)) for v in V], INK, 2.6)
for v in (430, 540):
    s = X(v) + Y(v)
    fig.line(*f(v, 0), *f(v, s), RED, 1.2, "3 4")
    fig.circle(*f(v, s), 4, fill=RED, stroke=RED)
    fig.text(f(v, s)[0] + 6, f(v, s)[1] - 9, f"{s:.3f}", 13, RED, "start")
fig.text(*f(371, 0.2), "X", 15, BLUE, weight="bold")
fig.text(*f(596, 0.12), "Y", 15, OCHRE, weight="bold")
fig.text(*f(625, 0.26), "sum", 13)
fig.save(__file__)
