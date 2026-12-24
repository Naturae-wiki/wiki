"""Eigenfunction expansion for a rod at uniform 100 K above its ends.

Left: partial sums of the sine series of the initial profile. Right: the solution at four times, in
units of L^2/D.

Used by content/differential-equations/partial-differential-equations/separation-of-variables.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/partial-differential-equations/fourier-modes-cooling-rod.py
"""
from math import exp, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    """Text rotated to read upwards, for the vertical axis."""
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{da}{extra}/>')


def line(pts, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def u(x, tau, nmax):
    """Partial sum up to mode nmax; x in units of L, tau = D t / L^2."""
    return sum(400 / (n * pi) * sin(n * pi * x) * exp(-(n * pi) ** 2 * tau) for n in range(1, nmax + 1, 2))


Y = lambda v: 262 - 1.62 * v


def frame(x0, title):
    path(f"M{x0} 40V262H{x0 + 250}")
    path("".join(f"M{x0 + 125 * i} 262v4" for i in range(3)) + "".join(f"M{x0} {Y(v):.1f}h-4" for v in range(0, 121, 20)))
    for i, s in enumerate(("0", "0.5", "1")):
        text(x0 + 125 * i, 279, s)
    for v in range(0, 121, 20):
        text(x0 - 7, Y(v) + 4, v, "end")
    text(x0 + 125, 299, f"position x / L")
    text(x0 + 125, 20, title)


frame(56, "building the initial profile from modes")
vtext(16, 151, "temperature (K above the ends)")
line([(56, Y(0)), (56, Y(100)), (306, Y(100)), (306, Y(0))], INK, 1.2)
for nmax, color, dash, pts in ((1, RED, "8 4", 24), (3, BLUE, "2 4", 32), (15, GREEN, "", 90)):
    line([(56 + 250 * i / pts, Y(u(i / pts, 0, nmax))) for i in range(pts + 1)], color, 1.9, dash)
for i, (s, color, dash) in enumerate(((f"n = 1", RED, "8 4"), (f"n = 1, 3", BLUE, "2 4"),
                                      (f"odd n up to 15", GREEN, ""))):
    path(f"M120 {176 + 20 * i}h30", color, 2, dash)
    text(158, 180 + 20 * i, s, "start", color)

frame(396, "each mode decays at its own rate")
for tau, color, dash in ((0.001, INK, ""), (0.03, BLUE, "8 4"), (0.1, GREEN, "2 4"), (0.3, RED, "")):
    pts = 90 if tau < 0.01 else 30
    line([(396 + 250 * i / pts, Y(u(i / pts, tau, 199))) for i in range(pts + 1)], color, 2.1, dash)
    text(521, Y(u(0.5, tau, 199)) + (-7 if tau in (0.001, 0.3) else 25), f"Dt/L² = {tau:g}", "middle", color)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
