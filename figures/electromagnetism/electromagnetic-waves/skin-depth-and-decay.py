"""Decay of a wave inside a good conductor, and skin depth against frequency.

Left: E and cB/|n| (scaled to equal amplitude) against depth in units of the skin depth, at the
instant when E is greatest at the surface; the envelope exp(-z/delta) is dashed.
Right: penetration depth from the exact complex wavenumber for copper (sigma = 5.95e7 S/m,
eps_r = 1) and for sea water (sigma = 4 S/m, eps_r = 80, both taken as constant).
Used by content/electromagnetism/electromagnetic-waves/waves-in-conductors.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electromagnetic-waves/skin-depth-and-decay.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=13, italic=False):
    slant = ' font-style="italic"' if italic else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}"{slant}>{s}</text>')


def line(points, color=INK, width=1.8, dash="", close=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + close
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def head(x, y, a, color=INK, size=9):
    """Arrowhead with its tip at (x, y), pointing at angle a (pixel axes, y downwards)."""
    bx, by, p, q = x - size * cos(a), y - size * sin(a), 0.4 * size * sin(a), 0.4 * size * cos(a)
    out.append(f'<path d="M{x:.1f} {y:.1f}L{bx - p:.1f} {by + q:.1f}L{bx + p:.1f} {by - q:.1f}z" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, size=9):
    a = atan2(y1 - y0, x1 - x0)
    line([(x0, y0), (x1 - 0.8 * size * cos(a), y1 - 0.8 * size * sin(a))], color, width)
    head(x1, y1, a, color, size)


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def axes(x0, y0, x1, y1, xt, yt):
    """Frame from (x0, y0) bottom left to (x1, y1) top right; ticks as (pixel, label)."""
    line([(x0, y1), (x0, y0), (x1, y0)], width=1.2)
    for x, s in xt:
        line([(x, y0), (x, y0 + 4)], width=1.2)
        text(x, y0 + 18, s)
    for y, s in yt:
        line([(x0, y), (x0 - 4, y)], width=1.2)
        text(x0 - 7, y + 4.5, s, "end")


def write(w, h):
    start = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([start, *out, "</svg>"]) + "\n", encoding="utf-8")


from cmath import sqrt as csqrt

E0, MU0, C = 8.8541878e-12, 4e-7 * pi, 299792458.0
X0, X1, Y0, Y1 = 50, 300, 270, 34


def px(z):
    return X0 + (X1 - X0) * z / 5


def py(v):
    return Y0 - (v + 0.4) / 1.5 * (Y0 - Y1)


axes(X0, Y0, X1, Y1, [(px(n), str(n)) for n in range(6)], [(py(v), s) for v, s in ((0, "0"), (0.5, "0.5"), (1, "1"))])
line([(X0, py(0)), (X1, py(0))], INK, 0.8)
zs = [i / 12 for i in range(61)]
for sign in (1, -1):
    line([(px(z), py(sign * exp(-z))) for z in zs if exp(-z) < 1.01 and (sign > 0 or exp(-z) < 0.39)], INK, 1.2, "5 4")
line([(px(z), py(exp(-z) * cos(z))) for z in zs], RED, 2.2)
line([(px(z), py(exp(-z) * cos(z + pi / 4))) for z in zs], BLUE, 2.2, "2 3")
dot(px(1), py(exp(-1)), 4)
text(px(1) + 10, py(exp(-1)) - 5, "1/e at one skin depth", "start")
text(px(0.62), py(0.79), "envelope", "start")
text(px(1.3), py(0.13), "E", color=RED, italic=True, size=15)
text(px(0.8), py(-0.24), "B", color=BLUE, italic=True, size=15)
text(X0 - 40, 18, "fields at one instant, relative", "start")
text((X0 + X1) / 2, 306, "depth z / δ")

X2, X3 = 420, 642


def fx(f):
    return X2 + (X3 - X2) * (log10(f) - 1) / 10


def dy(d):
    return Y0 - (log10(d) + 7) / 9 * (Y0 - Y1)


def depth(f, sigma, er):
    w = 2 * pi * f
    return 1 / csqrt(MU0 * er * E0 * w * w + 1j * MU0 * sigma * w).imag


axes(X2, Y0, X3, Y1, [(fx(10.0**n), s) for n, s in ((1, "10 Hz"), (3, "1 kHz"), (6, "1 MHz"), (9, "1 GHz"))],
     [(dy(10.0**n), s) for n, s in ((-6, "1 μm"), (-3, "1 mm"), (0, "1 m"), (2, "100 m"))])
fs = [10 ** (1 + i / 5) for i in range(51)]
line([(fx(f), dy(depth(f, 1 / 1.68e-8, 1))) for f in fs], RED, 2.2)
line([(fx(f), dy(depth(f, 4, 80))) for f in fs], BLUE, 2.2, "7 4")
text(fx(3e4), dy(3e-5), "copper", "end", RED)
text(fx(2e5), dy(2.2), "sea water", "start", BLUE)
text(X2 - 48, 18, "penetration depth", "start")
text((X2 + X3) / 2, 306, "frequency")
write(660, 316)
