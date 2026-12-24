"""Noise model of an amplifier fed by a resistive source, and its three contributions.

Left: the source resistance with its thermal noise voltage, and the amplifier replaced by a
noiseless one with a voltage and a current noise source at the input. Right: noise density at the
input against source resistance, for a voltage noise of 5 nV and a current noise of 0.5 pA per
root hertz at 300 K.
Used by content/electromagnetism/electronics/electronic-noise.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electronics/amplifier-noise-against-source-resistance.py
"""
from math import log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def line(points, color=INK, width=1.5, dash=""):
    """Polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


def text(x, y, s, color=INK, anchor="start", size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{extra}>{s}</text>')


def vtext(x, y, s):
    text(0, 0, s, anchor="middle", extra=f' transform="translate({x} {y}) rotate(-90)"')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(a, b, after=""):
    """Symbol with a subscript, then more text back on the baseline."""
    return f'{it(a)}<tspan font-size="10" dy="4">{b}</tspan><tspan dy="-4">{after}</tspan>'


def dot(x, y, color=INK, r=3, fill=None):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>')


def box(x, y, w, h, color=INK):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{color}" '
               f'stroke-width="1.5"/>')


def head(x, y, d, color=INK):
    """Arrowhead with its tip at (x, y), pointing r, l, u or d."""
    p = {"r": "-9 -4v8", "l": "9 -4v8", "u": "-4 9h8", "d": "-4 -9h8"}[d]
    out.append(f'<path d="M{x:.1f} {y:.1f}l{p}z" fill="{color}"/>')


W, H = 660, 300
KT = 1.380649e-23 * 300
EN, IN = 5e-9, 0.5e-12


def source(x, y, r=13):
    """Noise source: a circle with a wavy line in it."""
    dot(x, y, r=r, fill="#fff")
    out.append(f'<path d="M{x - 8} {y}q4 -9 8 0t8 0" fill="none" stroke="{INK}" stroke-width="1.5"/>')


# --- Left: circuit ---
line([(40, 120), (40, 232)])
line([(40, 120), (52, 120)])
line([(52, 120), (55, 112), (61, 128), (67, 112), (73, 128), (79, 112), (85, 128), (88, 120)])
line([(88, 120), (230, 120)])
source(40, 180)
line([(130, 120), (130, 232)])
source(130, 180)
source(172, 120)
line([(28, 232), (270, 232)])
for i in range(3):
    line([(142 + 4 * i, 237 + 5 * i), (166 - 4 * i, 237 + 5 * i)])
line([(154, 232), (154, 237)])
line([(230, 90), (230, 180), (290, 135), (230, 90)])
line([(290, 135), (312, 135)])
line([(230, 160), (215, 160), (215, 232)])
for x, y in ((130, 120), (130, 232), (215, 232), (154, 232)):
    dot(x, y, r=2.5)
line([(110, 72), (110, 262)], GREEN, 1, "3 4")
text(62, 102, sub("R", "s"))
text(59, 185, sub("e", "R"), BLUE)
text(149, 185, sub("i", "n"), GREEN)
text(165, 100, sub("e", "n"), RED)
text(236, 139, "ideal")
text(56, 66, "source", anchor="middle")
text(200, 66, "real amplifier", anchor="middle")
text(165, 22, "Noise moved to the input", anchor="middle")

# --- Right: density against source resistance ---
X0, X1, Y0, Y1 = 395, 640, 240, 45


def px(r):
    """Source resistance, logarithmic from 100 ohm to 1 megohm."""
    return X0 + (log10(r) - 2) / 4 * (X1 - X0)


def py(e):
    """Density in V per root hertz, logarithmic from 1 to 1000 nV."""
    return Y0 - (log10(e) + 9) / 3 * (Y0 - Y1)


def thermal(r):
    return sqrt(4 * KT * r)


rs = [10 ** (2 + i / 10) for i in range(41)]
line([(X0, Y1), (X0, Y0), (X1, Y0)], width=1)
for r, s in ((1e2, "100"), (1e3, "1 k"), (1e4, "10 k"), (1e5, "100 k"), (1e6, "1 M")):
    line([(px(r), Y0), (px(r), Y0 + 4)], width=1)
    text(px(r), Y0 + 18, s, anchor="middle")
for e in (1, 10, 100, 1000):
    line([(X0 - 4, py(e * 1e-9)), (X0, py(e * 1e-9))], width=1)
    text(X0 - 7, py(e * 1e-9) + 4, e, anchor="end")
line([(px(rs[0]), py(EN)), (px(rs[-1]), py(EN))], RED, 1.8, "7 4")
line([(px(r), py(thermal(r))) for r in (rs[0], rs[-1])], BLUE, 1.8, "2 3")
line([(px(r), py(IN * r)) for r in (1e-9 / IN, rs[-1])], GREEN, 1.8, "9 3 2 3")
line([(px(r), py(sqrt(EN ** 2 + thermal(r) ** 2 + (IN * r) ** 2))) for r in rs], INK, 2.4)
r = EN / IN
dot(px(r), py(sqrt(2 * EN ** 2 + thermal(r) ** 2)), INK, 4)
text(px(3.2e5), py(5e-9) + 17, sub("e", "n"), RED)
text(px(110), py(1.35e-9) - 14, sub("e", "R"), BLUE)
text(px(7e3), py(1.6e-9), sub("i", "n", it(" R")) + '<tspan font-size="10" dy="4">s</tspan>', GREEN)
text(px(7e4), py(9e-8), "total", anchor="end")
text((X0 + X1) / 2, Y0 + 40, "source resistance (Ω)", anchor="middle")
vtext(X0 - 42, (Y0 + Y1) / 2, "input noise (nV/√Hz)")
text((X0 + X1) / 2, 22, "Which noise dominates?", anchor="middle")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">\n')
Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")
