"""The Feynman propagator of a free scalar field: its contour and its size.

Left: the plane of complex p0. The poles sit at +(omega - i eps) and -(omega - i eps); the integral
runs along the real axis and is closed below for z0 > 0, above for z0 < 0. Right: |D_F| / m^2 from
the closed forms, m K1(mr)/(4 pi^2 r) at spacelike distance r and |H1^(2)(m tau)| m/(8 pi tau) at
timelike separation tau.
Used by content/quantum-field-theory/canonical-quantization/feynman-propagator.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/canonical-quantization/feynman-propagator-contour.py
"""
from math import log10, pi
from pathlib import Path

from scipy.special import hankel2, kv

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 310
CX, CY, R = 160, 150, 112        # left plot: origin and radius of the closing arcs
X0, X1, Y0, Y1 = 410, 664, 252, 30   # right plot frame
S_MAX, LO, HI = 6.0, -6, 0       # right plot: largest separation, decades shown


def px(s):
    return X0 + s / S_MAX * (X1 - X0)


def py(v):
    return Y0 - (log10(v) - LO) / (HI - LO) * (Y0 - Y1)


def curve(f):
    pts = [0.17 + (S_MAX - 0.17) * (i / 60) ** 1.5 for i in range(61)]
    return " ".join(f"{px(s):.1f},{py(f(s)):.1f}" for s in pts)


def spacelike(s):
    return kv(1, s) / (4 * pi**2 * s)


def timelike(s):
    return abs(hankel2(1, s)) / (8 * pi * s)


def cross(x, y):
    return f"M{x - 5} {y - 5}l10 10m0 -10l-10 10"


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<g fill="none">']
# --- Left: contour ---
out.append(f'<path d="M{CX} {CY + 134}V{CY - 128}m-4 7l4 -7l4 7M{CX - 140} {CY}H{CX + 144}" '
           f'stroke="{INK}" stroke-width="0.8"/>')
out.append(f'<path d="M{CX - R} {CY}A{R} {R} 0 0 0 {CX + R} {CY}" stroke="{BLUE}" '
           f'stroke-width="2" stroke-dasharray="7 4"/>')
out.append(f'<path d="M{CX - R} {CY}A{R} {R} 0 0 1 {CX + R} {CY}" stroke="{RED}" '
           f'stroke-width="2" stroke-dasharray="2 4"/>')
out.append(f'<path d="M{CX - R} {CY}H{CX + R}M{CX + 22} {CY - 6}l10 6l-10 6" stroke="{INK}" '
           f'stroke-width="2.6"/>')
out.append(f'<path d="{cross(CX + 66, CY + 18)}{cross(CX - 66, CY - 18)}" stroke="{INK}" '
           f'stroke-width="2"/>')
# --- Right: frame and curves ---
ticks = "".join(f"M{px(s):.1f} {Y0}v4" for s in range(7))
ticks += "".join(f"M{X0} {py(10.0**d):.1f}h-4" for d in range(LO, HI + 1))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" stroke="{INK}"/>')
out.append(f'<polyline points="{curve(timelike)}" stroke="{RED}" stroke-width="2" '
           f'stroke-dasharray="7 4"/>')
out.append(f'<polyline points="{curve(spacelike)}" stroke="{BLUE}" stroke-width="2"/>')
out.append("</g>")
# --- Text ---
p0, z0, om = "p⁰", "z⁰", "ωₚ"
out.append(f'<text x="{CX + 8}" y="{CY - 120}">Im {p0}</text>')
out.append(f'<text x="{CX + 118}" y="{CY - 8}">Re {p0}</text>')
out.append('<g text-anchor="middle">')
out.append(f'<text x="{CX + 62}" y="{CY + 42}">{om} − iε</text>')
out.append(f'<text x="{CX - 62}" y="{CY - 32}">−{om} + iε</text>')
out.append(f'<text x="{CX - 48}" y="{CY + 56}" fill="{BLUE}">{z0} &gt; 0:</text>'
           f'<text x="{CX - 48}" y="{CY + 71}" fill="{BLUE}">close below</text>')
out.append(f'<text x="{CX + 48}" y="{CY - 76}" fill="{RED}">{z0} &lt; 0:</text>'
           f'<text x="{CX + 48}" y="{CY - 61}" fill="{RED}">close above</text>')
for s in range(7):
    out.append(f'<text x="{px(s):.1f}" y="{Y0 + 17}">{s}</text>')
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="{Y0 + 38}">separation × m</text>')
out.append(f'<text transform="translate({X0 - 48} {(Y0 + Y1) / 2:.0f}) rotate(-90)">'
           'size of the propagator / m²</text>')
out.append('</g><g text-anchor="end">')
for d in range(LO, HI + 1):
    lab = "1" if d == 0 else "10⁻" + "⁰¹²³⁴⁵⁶"[-d]
    out.append(f'<text x="{X0 - 8}" y="{py(10.0**d) + 4:.1f}">{lab}</text>')
out.append("</g>")
out.append(f'<text x="{px(3.1):.0f}" y="{py(0.018):.0f}" fill="{RED}">timelike (dashed)</text>')
out.append(f'<text x="{px(1.2):.0f}" y="{py(3e-5):.0f}" fill="{BLUE}">spacelike (solid)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
