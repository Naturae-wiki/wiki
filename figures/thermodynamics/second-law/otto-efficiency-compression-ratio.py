"""Ideal Otto efficiency 1 - r^(1 - gamma) against the compression ratio r for three gases.

Used by content/thermodynamics/second-law/otto-cycle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/otto-efficiency-compression-ratio.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12.5" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(pts, color=INK, width=2.2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=2.2):
    """Straight arrow from (x1, y1) to (x2, y2)."""
    n = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4.5 * uy:.1f},{by + 4.5 * ux:.1f} '
               f'{bx + 4.5 * uy:.1f},{by - 4.5 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


Y0, Y1 = 250, 25


def eta(r, g):
    return 100 * (1 - r ** (1 - g))


def at(r, e):
    return 60 + (r - 1) / 19 * 430, Y0 - e / 90 * (Y0 - Y1)


xa, xb = at(8, 0)[0], at(12, 0)[0]
out.append(f'<rect x="{xa:.1f}" y="{Y1}" width="{xb - xa:.1f}" height="{Y0 - Y1}" fill="#eee6d6"/>')
text((xa + xb) / 2, Y0 - 24, "typical petrol")
text((xa + xb) / 2, Y0 - 9, "engines")
path(f"M60 {Y1 - 6}V{Y0}H494")
for r in (1, 4, 8, 12, 16, 20):
    x = at(r, 0)[0]
    path(f"M{x:.1f} {Y0}v4")
    text(x, Y0 + 18, str(r))
for e in range(0, 81, 20):
    y = at(1, e)[1]
    path(f"M60 {y:.1f}h-4")
    text(52, y + 4, str(e), INK, "end")
for g, color, dash, name in ((5 / 3, BLUE, "7 4", "γ = 5/3, monatomic"), (1.4, RED, "", "γ = 1.4, cool air"),
                             (1.3, GREEN, "2 3", "γ = 1.3, hot gases")):
    curve([at(1 + 19 * (k / 32) ** 2, eta(1 + 19 * (k / 32) ** 2, g)) for k in range(33)], color, 2.4, dash)
    x, y = at(20, eta(20, g))
    text(x + 7, y + 4, name, color, "start")
x, y = at(10, eta(10, 1.4))
dot(x, y, RED)
text(x, y - 11, f"{eta(10, 1.4):.1f} %", RED)
text(275, Y0 + 40, "compression ratio r")
text(0, 0, "ideal efficiency (%)", extra=f' transform="translate(18 {(Y0 + Y1) / 2}) rotate(-90)"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
