"""Potential of a field with spontaneous symmetry breaking.

Left: V along the real direction in units of lambda v^4 / 4, for a negative and a positive
quadratic term of equal size. Right: the plane of a complex field from above, with contours of
the potential, the circle of minima and the two directions of fluctuation.
Used by content/quantum-field-theory/electroweak-theory/spontaneous-symmetry-breaking.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/electroweak-theory/hidden-symmetry-potential.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310


def V(f, sign):
    """Potential divided by lambda v^4 / 4, with f = phi / v and sign that of the quadratic term."""
    return sign * 2 * f * f + f ** 4


def x(f):
    return 50 + (f + 1.6) / 3.2 * 256


def y(u):
    return 255 - (u + 1.2) / 3.4 * 215


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
ticks = "".join(f"M{x(k):.1f} 255v4" for k in (-1, 0, 1)) + "".join(f"M50 {y(k):.1f}h-4" for k in (-1, 0, 1, 2))
out.append(f'<path d="M50 40V255H306{ticks}" fill="none" stroke="{INK}"/>')
for sign, color, dash in ((1, INK, ' stroke-dasharray="7 4"'), (-1, BLUE, "")):
    fs = [i / 40 for i in range(-64, 65)]
    pts = " ".join(f"{x(f):.1f},{y(V(f, sign)):.1f}" for f in fs if V(f, sign) <= 1.95)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
for f in (-1, 1):
    out.append(f'<circle cx="{x(f):.1f}" cy="{y(-1):.1f}" r="5" fill="{RED}"/>')
out += [f'<text x="{x(k):.1f}" y="272">{t}</text>' for k, t in ((-1, "−v"), (0, "0"), (1, "+v"))]
out += [f'<text x="42" y="{y(k) + 4:.1f}" text-anchor="end">{str(k).replace("-", "−")}</text>' for k in (-1, 0, 1, 2)]
out.append('<text x="178" y="296">field φ</text>')
out.append('<text transform="translate(16 148) rotate(-90)">V / (λv⁴/4)</text>')
out.append(f'<path d="M100 22h28" stroke="{INK}" stroke-width="2.2" stroke-dasharray="7 4"/><text x="134" y="26" text-anchor="start">V = +½μ²φ² + ¼λφ⁴</text>')
out.append(f'<path d="M100 42h28" stroke="{BLUE}" stroke-width="2.2"/><text x="134" y="46" text-anchor="start" fill="{BLUE}">V = −½μ²φ² + ¼λφ⁴</text>')

# --- Right: seen from above; R pixels correspond to v ---
CX, CY, R = 510, 152, 82
out.append(f'<path d="M{CX - 130} {CY}H{CX + 136}M{CX} {CY + 124}V{CY - 128}" stroke="{INK}" stroke-width="0.8"/>')
for level in (-0.75, -0.4, 0.0):  # f^4 - 2 f^2 = level
    for s in (-1, 1):
        r2 = 1 + s * sqrt(1 + level)
        if r2 > 0.01:
            out.append(f'<circle cx="{CX}" cy="{CY}" r="{R * sqrt(r2):.1f}" fill="none" stroke="#a79f95" stroke-dasharray="2 3"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="3" fill="{INK}"/>')
# Radial arrow h.
xa = CX + R
out.append(f'<path d="M{xa} {CY}H{xa + 36}M{xa + 28} {CY - 5}L{xa + 37} {CY}l-9 5" fill="none" stroke="{GREEN}" stroke-width="2.6"/>')
# Angular arrow pi, along the circle from 0 to 38 degrees.
a = 38 * pi / 180
ex, ey = CX + R * cos(a), CY - R * sin(a)
out.append(f'<path d="M{xa} {CY}A{R} {R} 0 0 0 {ex:.1f} {ey:.1f}M{ex + 12:.1f} {ey + 1:.1f}L{ex:.1f} {ey:.1f}L{ex + 1:.1f} {ey + 13:.1f}" '
           f'fill="none" stroke="{RED}" stroke-width="3"/>')
out.append(f'<circle cx="{xa}" cy="{CY}" r="5.5" fill="{INK}"/>')


def label(px, py, text, color, w):
    out.append(f'<rect x="{px - w / 2}" y="{py - 12}" width="{w}" height="16" fill="#ffffff"/>'
               f'<text x="{px}" y="{py}" font-size="14" fill="{color}">{text}</text>')


label(xa + 30, CY + 22, "h", GREEN, 14)
label(xa + 14, CY - 34, "π", RED, 14)
out.append(f'<text x="{CX + 139}" y="{CY + 4}" text-anchor="start">Re φ</text>')
out.append(f'<text x="{CX + 8}" y="{CY - 122}" text-anchor="start">Im φ</text>')
out.append(f'<text x="{CX}" y="296" fill="{BLUE}">solid circle: minima, |φ| = v/√2</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
