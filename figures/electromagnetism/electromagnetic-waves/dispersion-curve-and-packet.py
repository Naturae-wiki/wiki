"""Dispersion relation of a plasma, and a wave packet that travels and spreads in it.

Left: omega^2 = wp^2 + c^2 k^2 with, at ck = wp, the slope of the line from the origin (phase
velocity) and of the tangent (group velocity). Right: a packet of Gaussian spectrum centred there,
summed numerically at three times; the dot follows one crest (phase velocity), the bar the centre
(group velocity).
Used by content/electromagnetism/electromagnetic-waves/dispersion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electromagnetic-waves/dispersion-curve-and-packet.py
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


# units: c = wp = 1
K0, SK = 1.0, 0.13                       # mean wavenumber and spectral width


def w(k):
    return sqrt(1 + k * k)


VP, VG = w(K0) / K0, K0 / w(K0)
X0, X1, Y0, Y1 = 52, 268, 262, 34


def px(k):
    return X0 + (X1 - X0) * k / 2.4


def py(v):
    return Y0 - (Y0 - Y1) * v / 2.6


axes(X0, Y0, X1, Y1, [(px(n), str(n)) for n in (0, 1, 2)], [(py(n), str(n)) for n in (0, 1, 2)])
line([(px(0), py(0)), (px(2.4), py(2.4))], INK, 1.1, "2 3")
line([(px(i / 20), py(w(i / 20))) for i in range(49)], INK, 2.4)
line([(px(0), py(0)), (px(1.62), py(1.62 * VP))], RED, 1.7, "7 4")
line([(px(k), py(w(K0) + VG * (k - K0))) for k in (0.1, 2.0)], BLUE, 1.9)
dot(px(K0), py(w(K0)), 5)
for v, label, color, dash in ((0.68, "vacuum, ω = ck", INK, "2 3"), (0.42, "slope ω/k", RED, "7 4"),
                              (0.16, "slope dω/dk", BLUE, "")):
    line([(px(0.98), py(v)), (px(1.24), py(v))], color, 1.8, dash)
    text(px(1.3), py(v) + 4.5, label, "start", color)
text(X0 - 36, 18, "ω / ωp", "start")
text((X0 + X1) / 2, 298, "ck / ωp")

XA, XB, TIMES = 312, 648, (0, 15, 60)
LO, HI = -20, 66


def qx(z):
    return XA + (XB - XA) * (z - LO) / (HI - LO)


N = 24
KS = [K0 + SK * 3 * i / N for i in range(-N, N + 1)]
G = [exp(-(((k - K0) / SK) ** 2) / 2) for k in KS]
NORM = sum(G)


def wave(z, t):
    re = sum(g * cos(k * z - w(k) * t) for k, g in zip(KS, G)) / NORM
    im = sum(g * sin(k * z - w(k) * t) for k, g in zip(KS, G)) / NORM
    return re, hypot(re, im)


for n, t in enumerate(TIMES):
    yc = 78 + 82 * n
    lo, hi = (max(LO, VG * t - 32), min(HI, VG * t + 32)) if t else (LO, 22)
    zs = [lo + (hi - lo) * i / 150 for i in range(151)]
    line([(XA, yc), (XB, yc)], INK, 0.8)
    val = [wave(z, t) for z in zs]
    line([(qx(z), yc - 31 * v[1]) for z, v in list(zip(zs, val))[::5]], BLUE, 1.2, "5 3")
    line([(qx(z), yc - 31 * v[0]) for z, v in zip(zs, val)], INK, 1.5)
    line([(qx(VG * t), yc - 34), (qx(VG * t), yc + 34)], BLUE, 2.4)
    text(XB, yc - 26, f"t = {t}", "end")
    crest = VP * t
    if t < 60:                         # later that crest has left the packet
        dot(qx(crest), yc - 31 * wave(crest, t)[0], 4.5, RED)
text((XA + XB) / 2, 298, "position, in units of c / ωp")
text(XA, 18, "a packet at three times, in units of 1 / ωp", "start")
write(660, 310)
