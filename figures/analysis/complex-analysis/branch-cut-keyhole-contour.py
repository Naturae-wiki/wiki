"""Keyhole contour around a branch cut along the positive real axis.

Used for the integral of x^(a-1) / (1 + x) from 0 to infinity, 0 < a < 1. The cut runs from the
branch point z = 0 to infinity along the positive real axis; arg z is 0 on its upper edge and
2 pi on its lower edge. The contour encloses the pole at z = -1. The script evaluates the
integral numerically (midpoint rule after the substitution x = e^t) for a = 1/2 and a = 1/3 and
compares it with pi / sin(pi a).
Used by content/analysis/complex-analysis/branch-cuts-and-riemann-surfaces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/complex-analysis/branch-cut-keyhole-contour.py
"""
from math import asin, cos, exp, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 640, 320
CX, CY = 190, 160          # pixel position of z = 0
R, r, GAP = 130, 18, 6     # big radius, small radius, half-gap between the cut edges (pixels)
S = 70                     # pixels per unit of z, for placing the pole at -1


def integral(a, lo=-60.0, hi=60.0, n=200000):
    """Integral of x^(a-1)/(1+x) over (0, inf) with x = e^t: integrand e^(a t)/(1 + e^t)."""
    h = (hi - lo) / n
    tot = 0.0
    for k in range(n):
        t = lo + (k + 0.5) * h
        tot += exp(a * t) / (1 + exp(t)) if t < 0 else exp((a - 1) * t) / (1 + exp(-t))
    return tot * h


VALUES = [(a, integral(a), pi / sin(pi * a)) for a in (0.5, 1 / 3)]


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def arrow(x, y, ang, color):
    """Arrowhead at (x, y) pointing in direction ang (radians, SVG y down)."""
    pts = []
    for da in (2.6, -2.6):
        pts.append(f"{x + 8 * cos(ang + da):.0f} {y + 8 * sin(ang + da):.0f}")
    return f'<path d="M{pts[0]}L{x:.0f} {y:.0f}L{pts[1]}" fill="none" stroke="{color}" stroke-width="2"/>'


aB = asin(GAP / R)
ab = asin(GAP / r)
xB, xb = R * cos(aB), r * cos(ab)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M{CX - R - 30} {CY}H{CX}M{CX} {CY - R - 20}V{CY + R + 20}" stroke="{INK}" stroke-width="0.7"/>')
# Branch cut: thick zigzag-hatched line from 0 to the right.
hatch = "".join(f"M{x} {CY - 4}l6 8" for x in range(CX + 4, CX + R + 30, 8))
out.append(f'<path d="M{CX} {CY}H{CX + R + 30}" stroke="{OCHRE}" stroke-width="2"/>')
out.append(f'<path d="{hatch}" stroke="{OCHRE}" stroke-width="1.2"/>')
# Keyhole contour: upper edge out, big circle anticlockwise, lower edge in, small circle clockwise.
d = (f"M{CX + xb:.0f} {CY - GAP}H{CX + xB:.0f}"
     f"A{R} {R} 0 1 0 {CX + xB:.0f} {CY + GAP}"
     f"H{CX + xb:.0f}"
     f"A{r} {r} 0 1 1 {CX + xb:.0f} {CY - GAP}Z")
out.append(f'<path d="{d}" fill="{BLUE}" fill-opacity="0.08" stroke="{BLUE}" stroke-width="2"/>')
out.append(arrow(CX + 75, CY - GAP, 0, BLUE))
out.append(arrow(CX + 75, CY + GAP, pi, BLUE))
out.append(arrow(CX, CY - R, pi, BLUE))
out.append(arrow(CX, CY + R, 0, BLUE))
# Branch point and pole.
out.append(f'<circle cx="{CX}" cy="{CY}" r="3.5" fill="{INK}"/>')
xp = CX - S
out.append(f'<path d="M{xp - 6} {CY - 6}l12 12M{xp - 6} {CY + 6}l12 -12" stroke="{RED}" stroke-width="2.5"/>')
out.append(f'<text x="{xp}" y="{CY + 22}" text-anchor="middle" fill="{RED}">−1</text>')
out.append(f'<text x="{CX + 34}" y="{CY - 14}" fill="{BLUE}">arg {it("z")} = 0</text>')
out.append(f'<text x="{CX + 34}" y="{CY + 25}" fill="{BLUE}">arg {it("z")} = 2π</text>')
out.append(f'<text x="{CX + 98}" y="{CY - 98}" fill="{BLUE}">{it("R")}</text>')
out.append(f'<text x="{CX - 22}" y="{CY - 22}" fill="{BLUE}">ε</text>')
out.append(f'<text x="{CX + R + 8}" y="{CY - 10}" fill="{OCHRE}">cut</text>')

x0 = 380
lines = [
    (f'∫₀<tspan dy="-6" font-size="9">∞</tspan><tspan dy="6"> {it("x")}</tspan>'
     f'<tspan dy="-6" font-size="9">{it("a")}−1</tspan><tspan dy="6"> / (1 + {it("x")}) d{it("x")}</tspan>', "bold"),
    (f"= π / sin(π{it('a')}),  0 &lt; {it('a')} &lt; 1", ""),
    ("", ""),
    (f"× pole at −1, residue −e<tspan dy=\"-6\" font-size=\"9\">{it('i')}π{it('a')}</tspan>", ""),
    ("● branch point at 0; hatched line: cut", ""),
    ("", ""),
]
for a, num, exact in VALUES:
    lines.append((f"{it('a')} = {a:.4g}: numerical {num:.4f},", ""))
    lines.append((f"π / sin(π{it('a')}) = {exact:.4f}", ""))
y = 40
for text, weight in lines:
    if text:
        fw = f' font-weight="{weight}"' if weight else ""
        out.append(f'<text x="{x0}" y="{y}"{fw}>{text}</text>')
    y += 24
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(VALUES)
