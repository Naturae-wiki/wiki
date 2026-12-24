"""An elliptical state of polarization, its two circular parts, and the energy flux of three states.

State: Ax = 3, Ay = 2, phase 60 degrees. Left: path of the tip of E at a fixed point, seen by an
observer whom the wave approaches, with semi-axes a, b and tilt psi from the Stokes parameters.
Middle: the same state as the sum of two vectors turning in opposite senses, drawn at the instant
of greatest field. Right: E^2 against time for a linear, this elliptical and a circular state of
equal intensity.
Used by content/electromagnetism/electromagnetic-waves/wave-polarization.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electromagnetic-waves/ellipse-circles-and-flux.py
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


AX, AY, D = 3.0, 2.0, radians(60)
S0, S1, S2, S3 = AX**2 + AY**2, AX**2 - AY**2, 2 * AX * AY * cos(D), 2 * AX * AY * sin(D)
PSI = atan2(S2, S1) / 2
a, b = (sqrt(S0 + S3) + sqrt(S0 - S3)) / 2, (sqrt(S0 + S3) - sqrt(S0 - S3)) / 2
U = 27                                     # pixels per unit of field


def ellipse(xc, yc, color, n=60):
    pts = [(xc + U * AX * cos(t), yc - U * AY * cos(t - D)) for t in (2 * pi * i / n for i in range(n))]
    line(pts, color, 2.2, close="z")
    return pts


def cross(xc, yc, r=100):
    arrow(xc - r, yc, xc + r, yc, INK, 1, 7)
    arrow(xc, yc + r - 8, xc, yc - r + 8, INK, 1, 7)
    text(xc + r, yc + 17, "x", italic=True)
    text(xc + 12, yc - r + 16, "y", italic=True)


# --- left: the ellipse ---
xc, yc = 112, 150
cross(xc, yc)
line([(xc - U * AX, yc - U * AY), (xc + U * AX, yc - U * AY), (xc + U * AX, yc + U * AY), (xc - U * AX, yc + U * AY)],
     INK, 1, "2 3", "z")
pts = ellipse(xc, yc, RED)
for i in (22, 52):
    (x0, y0), (x1, y1) = pts[i], pts[i + 1]
    head(x1, y1, atan2(y1 - y0, x1 - x0), RED, 11)
ca, sa = cos(PSI), sin(PSI)
line([(xc, yc), (xc + U * a * ca, yc - U * a * sa)], BLUE, 2)
line([(xc, yc), (xc - U * b * sa, yc - U * b * ca)], BLUE, 2, "5 3")
text(xc + 50, yc - 36, "a", color=BLUE, italic=True, size=15)
text(xc - 24, yc - 26, "b", color=BLUE, italic=True, size=15)
line([(xc + 34 * cos(PSI * i / 6), yc - 34 * sin(PSI * i / 6)) for i in range(7)], INK, 1.2)
text(xc + 47, yc - 6, "ψ", size=14)
text(xc, 262, "ellipse in its box 2Ax by 2Ay")

# --- middle: two rotating vectors ---
xc = 340
cross(xc, yc)
rp, rm = (a + b) / 2, (a - b) / 2
ellipse(xc, yc, RED)
line([(xc + U * rp * cos(pi * i / 24), yc - U * rp * sin(pi * i / 24)) for i in range(48)], GREEN, 1.6, "7 4", "z")
t = PSI + radians(40)                      # an instant after the greatest field
tx, ty = xc + U * rp * cos(t), yc - U * rp * sin(t)
u = 2 * PSI - t
line([(tx + U * rm * cos(pi * i / 12), ty - U * rm * sin(pi * i / 12)) for i in range(24)], BLUE, 1.6, "2 3", "z")
arrow(xc, yc, tx, ty, GREEN, 2.4, 10)
arrow(tx, ty, tx + U * rm * cos(u), ty - U * rm * sin(u), BLUE, 2.4, 9)
dot(tx + U * rm * cos(u), ty - U * rm * sin(u), 4, RED)
g = radians(200)
head(xc + U * rp * cos(g), yc - U * rp * sin(g), -g - pi / 2, GREEN, 11)
g = radians(130)
head(tx + U * rm * cos(g), ty - U * rm * sin(g), -g + pi / 2, BLUE, 9)
text(xc, 262, "two opposite rotations added")

# --- right: E^2 against time ---
X0, X1, Y0, Y1 = 492, 645, 232, 62
axes(X0, Y0, X1, Y1, [(X0, "0"), ((X0 + X1) / 2, "½"), (X1, "1")], [(Y0, "0"), ((Y0 + Y1) / 2, "1"), (Y1, "2")])
ts = [i / 48 for i in range(49)]
for f, color, dash in ((lambda s: 2 * cos(2 * pi * s) ** 2, INK, "7 4"),
                       (lambda s: 2 * ((a * cos(2 * pi * s)) ** 2 + (b * sin(2 * pi * s)) ** 2) / S0, RED, ""),
                       (lambda s: 1, GREEN, "2 3")):
    line([(X0 + (X1 - X0) * s, Y0 - (Y0 - Y1) * f(s) / 2) for s in ts], color, 2, dash)
text(X0 - 26, 44, "E² / its mean", "start")
text((X0 + X1) / 2, 268, "time / period")
for x, s, color, dash in ((356, "linear", INK, "7 4"), (446, "elliptical", RED, ""), (560, "circular", GREEN, "2 3")):
    line([(x, 292), (x + 26, 292)], color, 2, dash)
    text(x + 32, 296.5, s, "start", color)
write(660, 306)
