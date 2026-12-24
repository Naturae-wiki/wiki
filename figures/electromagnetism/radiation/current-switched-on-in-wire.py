"""Long straight wire whose current I jumps from 0 to a constant at t = 0.

Left: seen from a point at distance s, only the part of the wire within c t of it appears to carry
current; drawn at c t = 1.8 s. Right: magnetic field, relative to its final value, against time at
fixed distance, B / B_static = ct / sqrt((ct)^2 - s^2), zero before ct = s.
Used by content/electromagnetism/radiation/retarded-potentials.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/radiation/current-switched-on-in-wire.py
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


XW, XP, YC, S = 90, 172, 160, 58          # wire column, observer column, row, pixels for s
CT = 1.8                                  # radius of the visible region at the instant drawn, in s
h = S * sqrt(CT * CT - 1)
text(150, 18, "seen from P at time t = 1.8 s/c")
line([(XW, 34), (XW, YC - h)], INK, 2, "2 4")
line([(XW, YC + h), (XW, 286)], INK, 2, "2 4")
line([(XW, YC + h), (XW, YC - h)], RED, 5)
head(XW, YC - 38, -pi / 2, RED, 15)
line([(XP, YC), (XW, YC - h)], BLUE, 1.6, "7 4")
line([(XP, YC), (XW, YC + h)], BLUE, 1.6, "7 4")
line([(XP, YC), (XW, YC)], INK, 1.2)
dot(XP, YC, 5)
text(XP + 9, YC + 5, "P", "start", italic=True, size=14)
text((XW + XP) / 2 + 2, YC - 6, "s", italic=True, size=14)
text(XP - 30, YC - 48, "ct", "start", BLUE, 14, True)
text(XP - 30, YC + 58, "ct", "start", BLUE, 14, True)
text(XW - 10, YC - 8, "current I", "end", RED)
text(XW - 10, YC + 10, "visible", "end", RED)
text(XW + 12, 44, "current not yet seen", "start")
text(XW + 12, 284, "current not yet seen", "start")

X0, X1, Y0, Y1, TOP = 356, 640, 256, 40, 4.0


def px(u):
    return X0 + (X1 - X0) * u / 5


def py(v):
    return Y0 - (Y0 - Y1) * v / TOP


axes(X0, Y0, X1, Y1, [(px(n), str(n)) for n in range(6)], [(py(n), str(n)) for n in range(5)])
text(X0 - 26, 18, "B at P, relative to the static value", "start")
text((X0 + X1) / 2, 292, "time ct / s")
line([(px(0), py(1)), (px(5), py(1))], INK, 1.3, "7 4")
line([(px(1), Y0), (px(1), Y1)], INK, 1, "2 3")
line([(px(0), py(0)), (px(1), py(0))], RED, 3.2)
us = [1 / sqrt(1 - 1 / (1.02 + 2.98 * (1 - i / 60) ** 2) ** 2) for i in range(61)]
line([(px(u), py(u / sqrt(u * u - 1))) for u in us if u <= 5], RED, 2.4)
text(px(1.35), py(3.1), "front arrives at t = s/c", "start")
text(px(0.08), py(1) - 7, "static", "start")
text(px(2.2), py(1.45), "settles from above", "start", RED)
write(660, 306)
