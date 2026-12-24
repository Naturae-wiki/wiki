"""The Dirac delta as a limit, and why delta(2x) = delta(x)/2.

Left: normalized Gaussians of standard deviation 0.5, 0.2 and 0.1, all of area 1. Right: one of
them, eta(x), and eta(2x), which has the same height, half the width and so half the area.
Used by content/analysis/distributions-and-function-spaces/dirac-delta.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/distributions-and-function-spaces/dirac-delta-narrowing-and-scaling.py
"""
from math import exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none", opacity=""):
    """Stroked path; dash and opacity are optional."""
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    opacity = f' fill-opacity="{opacity}"' if opacity else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dash}{opacity}/>')


def poly(points):
    """Pixel points -> path data."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def frange(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


Y0 = 230


def gauss(x, s):
    return exp(-x * x / (2 * s * s)) / (s * sqrt(2 * pi))


def lx(x):
    return 165 + x * 85


def rx(x):
    return 500 + x * 170


def y(v):
    return Y0 - v * 45


def z(v):
    return Y0 - v * 85


# --- Left: the narrowing family ---
path(f"M{lx(-1.6):.1f} {Y0}H{lx(1.7):.1f}l-6 -3m6 3l-6 3")
for s, color, dash, n in ((0.5, BLUE, "2 3", 40), (0.2, GREEN, "7 4", 50), (0.1, RED, "", 80)):
    path(poly([(lx(x), y(gauss(x, s))) for x in frange(-1.6, 1.6, n)]), color, 2, dash)
for x in (-1, 0, 1):
    path(f"M{lx(x)} {Y0}v4")
    text(lx(x), Y0 + 17, str(x).replace("-", "−"))
text(lx(0), Y0 + 40, it("x"))
text(lx(0), 20, "same area 1, smaller and smaller width")
for i, (s, color, dash) in enumerate(((0.1, RED, ""), (0.2, GREEN, "7 4"), (0.5, BLUE, "2 3"))):
    path(f"M205 {66 + 20 * i}h28", color, 2, dash)
    text(239, 70 + 20 * i, f'{it("σ")} = {s:g}', "start")

# --- Right: scaling the argument ---
for a, color, dash, op in ((1, BLUE, "", "0.18"), (2, RED, "6 4", "0.35")):
    pts = poly([(rx(x), z(gauss(a * x, 0.2))) for x in frange(-0.7, 0.7, 60)])
    path(pts + f"V{Y0}H{rx(-0.7):.1f}Z", "none", 0, fill=color, opacity=op)
    path(pts, color, 2, dash)
path(f"M{rx(-0.8):.1f} {Y0}H{rx(0.85):.1f}l-6 -3m6 3l-6 3")
for x in (-0.5, 0, 0.5):
    path(f"M{rx(x)} {Y0}v4")
    text(rx(x), Y0 + 17, f"{x:g}".replace("-", "−"))
text(rx(0), Y0 + 40, it("x"))
text(rx(0), 20, "same height, half the width: half the area")
path("M556 86h24", BLUE, 2)
text(586, 90, f'{it("η")}({it("x")})', "start")
text(586, 105, "area 1", "start")
path("M556 130h24", RED, 2, "6 4")
text(586, 134, f'{it("η")}(2{it("x")})', "start")
text(586, 149, "area 1/2", "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
