"""Electron diffraction from the rows of atoms on a nickel surface.

Left: electrons arrive along the normal; waves scattered at angle theta by neighbouring rows, a
distance D apart, differ in path by D sin(theta). Right: the angle of the first maximum,
sin(theta) = lambda / D with lambda = h / sqrt(2 m e V), against the accelerating voltage V, and two
of the maxima observed with the (111) face of nickel (54 V, 50 degrees; 65 V, 44 degrees).
Used by content/quantum-mechanics/origins/davisson-germer-experiment.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/origins/davisson-germer-geometry.py
"""
from math import asin, cos, degrees, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
H_PL, M_E, Q = 6.62607015e-34, 9.1093837139e-31, 1.602176634e-19    # SI, CODATA 2022
D = 0.3524e-9 * sqrt(3 / 8)      # row spacing on Ni(111), from the cube edge 0.3524 nm
W, H = 680, 320


def angle(v):
    """Angle in degrees of the first maximum at accelerating voltage v (volts)."""
    return degrees(asin(H_PL / sqrt(2 * M_E * Q * v) / D))


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{BLUE}"/></marker>'
     f'<marker id="b" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{RED}"/></marker></defs>']

# --- Left: surface rows and rays ---
YS, P, Q0 = 236, 90, 75          # surface row, spacing in pixels, first atom
TH = radians(50)
atoms = [Q0 + P * i for i in range(3)]
A, B = atoms[0], atoms[1]
for x in (A, B):
    o.append(f'<path d="M{x} 50V{YS - 10}" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#a)"/>')
    L = 150
    o.append(f'<path d="M{x} {YS}L{x + L * sin(TH):.1f} {YS - L * cos(TH):.1f}" stroke="{RED}" '
             f'stroke-width="1.8" stroke-dasharray="7 3" marker-end="url(#b)"/>')
# Foot of the perpendicular from B on the ray leaving A: extra path A-F = D sin(theta).
s = P * sin(TH)
fx, fy = A + s * sin(TH), YS - s * cos(TH)
o.append(f'<path d="M{A} {YS}L{fx:.1f} {fy:.1f}" stroke="{GREEN}" stroke-width="5"/>')
o.append(f'<path d="M{fx:.1f} {fy:.1f}L{B} {YS}" stroke="{INK}" stroke-dasharray="2 3"/>')
o.append(f'<path d="M{B} {YS - 48}A48 48 0 0 1 {B + 48 * sin(TH):.1f} {YS - 48 * cos(TH):.1f}" '
         f'fill="none" stroke="{INK}"/>')
o.append(f'<text x="{B + 23}" y="{YS - 54}">{it("θ")}</text>')
for i, x in enumerate(atoms):
    o.append(f'<circle cx="{x}" cy="{YS}" r="7"/>')
for x in atoms:                  # second layer, shifted by D / 3 as in a face-centred cubic stack
    o.append(f'<circle cx="{x + P / 3:.0f}" cy="{YS + 24}" r="6" fill="none" stroke="{INK}"/>')
o.append(f'<path d="M{B} {YS + 42}h{P}M{B} {YS + 37}v10M{B + P} {YS + 37}v10" stroke="{INK}"/>'
         f'<text x="{B + P / 2}" y="{YS + 60}" text-anchor="middle">D = 0.216 nm</text>')
o.append(f'<text x="{(A + B) / 2}" y="38" text-anchor="middle" fill="{BLUE}">incoming beam</text>')
o.append(f'<text x="212" y="118" fill="{RED}">scattered</text>')
o.append(f'<text x="22" y="{YS + 60}" fill="{GREEN}">extra path</text>'
         f'<text x="22" y="{YS + 76}" fill="{GREEN}">{it("D")} sin {it("θ")} (thick)</text>')

# --- Right: angle of the first maximum against voltage ---
X0, X1, Y0, Y1, V0, V1 = 400, 660, 266, 26, 20, 120


def px(v):
    return X0 + (v - V0) / (V1 - V0) * (X1 - X0)


def py(t):
    return Y0 - t / 90 * (Y0 - Y1)


o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for v in range(20, 121, 20):
    o.append(f'<path d="M{px(v):.1f} {Y0}v4" stroke="{INK}"/>'
             f'<text x="{px(v):.1f}" y="{Y0 + 17}" text-anchor="middle">{v}</text>')
for t in range(0, 91, 30):
    o.append(f'<path d="M{X0} {py(t):.1f}h-4" stroke="{INK}"/>'
             f'<text x="{X0 - 7}" y="{py(t) + 4:.1f}" text-anchor="end">{t}°</text>')
vmin = (H_PL / D) ** 2 / (2 * M_E * Q)
vs = [vmin * 1.00001] + [vmin + 0.12 * i * i for i in range(1, 27)] + [120]
o.append('<polyline points="' + " ".join(f"{px(v):.1f},{py(angle(v)):.1f}" for v in vs)
         + f'" fill="none" stroke="{INK}" stroke-width="2"/>')
o.append(f'<path d="M{px(vmin):.1f} {Y1}V{Y0}" stroke="{INK}" stroke-dasharray="3 4"/>'
         f'<text transform="translate({px(vmin) - 6:.1f} 200) rotate(-90)" text-anchor="middle">'
         f'no beam below {vmin:.0f} V</text>')
x, y = px(54), py(50)
o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{RED}"/>'
         f'<text x="{x + 12:.1f}" y="{y - 5:.1f}" fill="{RED}">observed: 54 V, 50°</text>')
x, y = px(65), py(44)
o.append(f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{BLUE}"/>'
         f'<text x="{x + 12:.1f}" y="{y - 1:.1f}" fill="{BLUE}">observed: 65 V, 44°</text>')
o.append(f'<text x="478" y="62">sin {it("θ")} = {it("h")} / ({it("D")} √(2{it("meV")}))</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 38}" text-anchor="middle">'
         f'accelerating voltage V (volts)</text>')
o.append(f'<text transform="translate(358 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
         f'angle of first maximum θ</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
