"""Two-port networks in cascade, and why the voltage gains of two sections do not simply multiply.

Left: port voltages and currents of two boxes joined in a chain. Right: amplitude ratio of two equal
RC low-pass sections, from the product of their chain matrices, and the square of the ratio of one
section alone.
Used by content/electromagnetism/circuits/two-port-networks.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/circuits/two-port-cascade-and-loading.py
"""
from math import log10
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


W, H = 660, 290

# --- Left: two boxes in a chain ---
for x, name in ((62, "M"), (212, "N")):
    box(x, 80, 76, 100)
    text(x + 38, 136, f'<tspan font-weight="bold">{name}</tspan>', anchor="middle", size=18)
for x0, x1 in ((14, 62), (138, 212), (288, 336)):
    for y in (100, 160):
        line([(x0, y), (x1, y)])
for x in (14, 175, 336):
    for y in (100, 160):
        dot(x, y, r=3)
for x, k in ((44, 1), (198, 2), (320, 3)):
    head(x, 100, "r", RED)
for x, k in ((36, 1), (175, 2), (314, 3)):
    text(x - 6, 86, sub("I", k), RED)
for x, k in ((14, 1), (175, 2), (336, 3)):
    text(x - 8, 135, sub("V", k), BLUE)
    text(x, 118, "+", BLUE, "middle")
    text(x, 153, "−", BLUE, "middle")
text(175, 215, "output of the first box", anchor="middle")
text(175, 233, "= input of the second", anchor="middle")
text(175, 30, "Boxes in a chain: multiply the matrices", anchor="middle")

# --- Right: gain of two RC sections ---
X0, X1, Y0, Y1 = 420, 645, 235, 50


def px(u):
    """u = omega R C, logarithmic from 0.01 to 10."""
    return X0 + (log10(u) + 2) / 3 * (X1 - X0)


def py(g):
    """Amplitude ratio, logarithmic from 0.01 to 1.5."""
    return Y0 - (log10(g) + 2) / 2.18 * (Y0 - Y1)


def section(u):
    """Chain matrix of a series R and a shunt C, in units R = 1."""
    return [[1 + 1j * u, 1], [1j * u, 1]]


def product(a, b):
    return [[sum(a[i][k] * b[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]


us = [10 ** (-2 + 3 * i / 60) for i in range(61)]
true = [1 / abs(product(section(u), section(u))[0][0]) for u in us]
naive = [1 / abs(section(u)[0][0]) ** 2 for u in us]
line([(X0, Y1), (X0, Y0), (X1, Y0)], width=1)
line([(px(u), py(g)) for u, g in zip(us, naive)], BLUE, 2, "6 4")
line([(px(u), py(g)) for u, g in zip(us, true)], RED, 2.2)
for u, s in ((0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10")):
    line([(px(u), Y0), (px(u), Y0 + 4)], width=1)
    text(px(u), Y0 + 18, s, anchor="middle")
for g, s in ((0.01, "0.01"), (0.1, "0.1"), (1, "1")):
    line([(X0 - 4, py(g)), (X0, py(g))], width=1)
    text(X0 - 7, py(g) + 4, s, anchor="end")
g = 1 / abs(product(section(1), section(1))[0][0])
dot(px(1), py(g), RED, 3.5)
dot(px(1), py(0.5), BLUE, 3.5, "#fff")
text(px(1) + 8, py(0.5) - 4, "1/2", BLUE)
text(px(1) - 9, py(g) + 13, "1/3", RED, "end")
text((X0 + X1) / 2, Y0 + 40, f'{it("ωRC")}', anchor="middle")
vtext(376, (Y0 + Y1) / 2, "output / input amplitude")
line([(X0 + 10, 180), (X0 + 36, 180)], RED, 2.2)
text(X0 + 42, 184, "chain matrix", RED)
line([(X0 + 10, 202), (X0 + 36, 202)], BLUE, 2, "6 4")
text(X0 + 42, 206, "one, squared", BLUE)
text((X0 + X1) / 2, 30, "Two RC sections", anchor="middle")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">\n')
Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")
