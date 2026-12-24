"""Molecules in a solid, a liquid and a gas of the same substance, seen in a plane.

The solid is a triangular lattice with small random displacements. The liquid holds discs at 86 per
cent of the solid's density, pushed apart from random starting points until they no longer overlap.
The gas has a few molecules, with arrows for their velocities. The gas is drawn far too dense: at
atmospheric pressure its molecules would be some ten diameters apart.
Used by content/thermodynamics/thermodynamic-phase-transitions/phases-of-matter.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/molecular-arrangements.py
"""
import random
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 250
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def curve(points, color=INK, width=2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    """Straight arrow with a filled head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * u, y1 - 8 * v
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 3.5 * v:.1f} {by + 3.5 * u:.1f}'
               f'L{bx + 3.5 * v:.1f} {by - 3.5 * u:.1f}Z" fill="{color}"/>')


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def vtext(x, y, s):
    """Text turned a quarter turn, for vertical axes."""
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


random.seed(5)
S, R = 180, 8.6                       # side of each box and radius of a molecule, in pixels
TOP = 30
BOXES = [(20, "solid", BLUE), (240, "liquid", GREEN), (460, "gas", RED)]


def solid():
    pts, a = [], 20.0
    for j in range(10):
        for i in range(9):
            x, y = 10 + a * i + (a / 2 if j % 2 else 0), 12 + a * sqrt(3) / 2 * j
            if x < S - 8:
                pts.append((x + random.uniform(-1.2, 1.2), y + random.uniform(-1.2, 1.2)))
    return pts


def liquid(n):
    """Random points in the lower part of the box, relaxed until neighbours do not overlap."""
    low = 24
    pts = [[random.uniform(R, S - R), random.uniform(low + R, S - R)] for _ in range(n)]
    for _ in range(3000):
        for i in range(n):
            for j in range(i):
                dx, dy = pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]
                d = hypot(dx, dy) or 1e-6
                if d < 2 * R + 0.4:
                    k = (2 * R + 0.4 - d) / d * 0.25
                    pts[i][0] += k * dx
                    pts[i][1] += k * dy
                    pts[j][0] -= k * dx
                    pts[j][1] -= k * dy
        for q in pts:
            q[0] = min(max(q[0], R + 1), S - R - 1)
            q[1] = min(max(q[1], low + R), S - R - 1)
    return pts


GAS = [(35, 40, 20), (120, 28, 160), (150, 95, 250), (70, 100, 310), (30, 145, 330), (115, 150, 200)]
sets = [solid(), liquid(73), [(x, y) for x, y, _ in GAS]]
for (x0, name, color), pts in zip(BOXES, sets):
    text(x0 + S / 2, 20, name, "middle", color, ' font-weight="bold"')
    out.append(f'<g fill="{color}" fill-opacity="0.35" stroke="{color}">')
    for x, y in pts:
        out.append(f'<circle cx="{x0 + x:.1f}" cy="{TOP + y:.1f}" r="{R}"/>')
    out.append("</g>")
    path(f"M{x0} {TOP}V{TOP + S}H{x0 + S}V{TOP}" + ("Z" if name == "gas" else ""), INK, 1.5)
for x, y, deg in GAS:
    c, s = cos(deg * pi / 180), sin(deg * pi / 180)
    arrow(460 + x + 10 * c, TOP + y + 10 * s, 460 + x + 34 * c, TOP + y + 34 * s, RED)
for (x0, *_), line in zip(BOXES, ("ordered, held in place", "crowded, free to slide past", "far apart, moving freely")):
    text(x0 + S / 2, TOP + S + 22, line, "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
