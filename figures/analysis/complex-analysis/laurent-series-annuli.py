"""The three Laurent series of f(z) = 1/((z-1)(z-2)) about z0 = 0.

The poles at 1 and 2 split the plane into a disk |z| < 1, a ring 1 < |z| < 2 and an outer
region |z| > 2. In each region the script computes a few Laurent coefficients a_n by the
trapezoid rule on a circle (radius 0.5, 1.5 and 3) and prints a_-1, the coefficient whose
2 pi i multiple is the integral of f around that circle.
Used by content/analysis/complex-analysis/laurent-series.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/complex-analysis/laurent-series-annuli.py
"""
import cmath
from math import pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 640, 330
CX, CY, S = 170, 165, 48          # pixel centre of z = 0 and pixels per unit


def f(z):
    return 1 / ((z - 1) * (z - 2))


def coeff(n, rho, m=512):
    """Laurent coefficient a_n from the contour integral on |z| = rho (trapezoid rule)."""
    total = 0
    for k in range(m):
        z = rho * cmath.exp(2j * pi * k / m)
        total += f(z) / z ** n
    return (total / m).real


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def num(x):
    v = round(x, 3)
    v = 0.0 if v == 0 else v
    return f"{v:g}".replace("-", "−")


REGIONS = [  # name, test radius, colour, dash
    ("disk |z| < 1", 0.5, GREEN, ""),
    ("ring 1 < |z| < 2", 1.5, BLUE, "7 4"),
    ("outside |z| > 2", 3.0, OCHRE, "2 4"),
]
a = [{n: coeff(n, rho) for n in range(-3, 3)} for _, rho, _, _ in REGIONS]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# Regions: outer square tinted, ring, disk.
out.append(f'<rect x="{CX - 156}" y="{CY - 156}" width="312" height="312" fill="{OCHRE}" fill-opacity="0.10"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{2 * S}" fill="#ffffff"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{2 * S}" fill="{BLUE}" fill-opacity="0.12"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{S}" fill="#ffffff"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{S}" fill="{GREEN}" fill-opacity="0.14"/>')
# Axes and boundary circles.
out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<path d="M{CX - 156} {CY}H{CX + 156}M{CX} {CY - 156}V{CY + 156}" stroke-width="0.8"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{S}" stroke-width="1.5"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{2 * S}" stroke-width="1.5"/>')
# Test circles on which the coefficients were computed.
for _, rho, col, dash in REGIONS:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{CX}" cy="{CY}" r="{round(rho * S)}" stroke="{col}" stroke-width="2"{d}/>')
out.append("</g>")
# Poles.
for p in (1, 2):
    x = CX + p * S
    out.append(f'<path d="M{x - 6} {CY - 6}l12 12M{x - 6} {CY + 6}l12 -12" stroke="{RED}" stroke-width="2.5"/>')
    out.append(f'<text x="{x + 4}" y="{CY + 20}" fill="{RED}">{p}</text>')
out.append(f'<text x="{CX - 14}" y="{CY + 16}">0</text>')
out.append(f'<text x="{CX + 116}" y="{CY - 8}">Re {it("z")}</text>')
out.append(f'<text x="{CX + 6}" y="{CY - 116}">Im {it("z")}</text>')

# Legend / table on the right.
x0 = 352
out.append(f'<text x="{x0}" y="34" font-weight="bold">{it("f")}({it("z")}) = 1/(({it("z")}−1)({it("z")}−2))</text>')
out.append(f'<text x="{x0}" y="54">× pole (residues −1 at 1, +1 at 2)</text>')
y = 88
for (name, rho, col, dash), co in zip(REGIONS, a):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x0} {y - 4}h30" stroke="{col}" stroke-width="2"{d}/>')
    out.append(f'<text x="{x0 + 38}" y="{y}">{name.replace("<", "&lt;")}, circle {it("r")} = {rho:g}</text>')
    out.append(f'<text x="{x0 + 38}" y="{y + 18}">{it("a")}₋₁ = {num(co[-1])},  {it("a")}₋₂ = {num(co[-2])},  {it("a")}₀ = {num(co[0])}</text>')
    y += 62
out.append(f'<text x="{x0}" y="{y + 4}" font-size="11">∮ {it("f")} d{it("z")} on each circle = 2π{it("i")}·{it("a")}₋₁</text>')
out.append(f'<text x="{x0}" y="{y + 20}" font-size="11">= 2π{it("i")} × (sum of residues inside)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
for (name, *_), co in zip(REGIONS, a):
    print(name, {n: round(v, 4) for n, v in co.items()})
