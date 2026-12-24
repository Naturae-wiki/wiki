"""Double refraction in calcite (n_o = 1.658, n_e = 1.486 at 590 nm).

Left: a beam at normal incidence on a plate whose optic axis is at 45 degrees; the extraordinary ray is
drawn at its true walk-off angle, tan(theta_r) = (n_o / n_e)^2 tan(theta). Right: the index seen by each
wave as a function of the direction of the wave vector.
Used by content/optics/wave-optics/birefringence.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/wave-optics/calcite-double-refraction.py
"""
from math import atan, cos, degrees, pi, radians, sin, tan
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330
NO, NE = 1.658, 1.486


def index(t):
    """Index of the extraordinary wave at angle t from the optic axis."""
    return (cos(t) ** 2 / NO ** 2 + sin(t) ** 2 / NE ** 2) ** -.5


TH = radians(45)
WALK = atan((NO / NE) ** 2 * tan(TH)) - TH

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round">']


def head(x, y, c):
    """Arrowhead pointing right with its tip at (x, y)."""
    return f'<path d="M{x:.1f} {y:.1f}l-9 -4v8z" fill="{c}" stroke="none"/>'


# --- Left: the plate. The optic axis rises to the right, so the e ray, which leans away from it, dips. ---
XA, XB, YB = 90, 260, 165               # faces of the plate and height of the beam
shift = (XB - XA) * tan(WALK)
out.append(f'<rect x="{XA}" y="60" width="{XB - XA}" height="200" fill="{INK}" fill-opacity=".07" '
           f'stroke="{INK}"/>')
out.append('<g fill="none">')
out.append(f'<path d="M15 {YB}H{XA}" stroke="{INK}" stroke-width="2.5"/>')
out.append(f'<path d="M{XA} {YB}H345" stroke="{RED}" stroke-width="2" stroke-dasharray="8 3"/>')
out.append(f'<path d="M{XA} {YB}L{XB} {YB + shift:.1f}H345" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="M112 138l48 -48" stroke="{GREEN}" stroke-width="2"/>')
out.append(f'<path d="M160 90l-9 3.500l5.500 5.500zM112 138l9 -3.500l-5.500 -5.500z" fill="{GREEN}"/>')
out.append('</g>')
out += [head(62, YB, INK), head(350, YB, RED), head(350, YB + shift, BLUE)]
for x in (150, 195, 240, 285, 315):     # polarization marks: dots (o), bars along E (e)
    out.append(f'<circle cx="{x}" cy="{YB}" r="3.5" fill="{RED}"/>')
for x in (172, 215, 300, 328):
    inside = x < XB
    y = YB + (x - XA) * tan(WALK) if inside else YB + shift
    a = WALK if inside else 0           # E is perpendicular to the ray, in the page
    dx, dy = -7 * sin(a), 7 * cos(a)
    out.append(f'<path d="M{x - dx:.1f} {y - dy:.1f}L{x + dx:.1f} {y + dy:.1f}" stroke="{BLUE}" '
               f'stroke-width="2.5"/>')
out.append(f'<text x="168" y="92" fill="{GREEN}">optic axis</text>')
out.append(f'<text x="345" y="{YB - 12}" text-anchor="end" fill="{RED}">ordinary</text>')
out.append(f'<text x="348" y="{YB + shift + 25:.1f}" text-anchor="end" fill="{BLUE}">extraord.</text>')
out.append(f'<text x="100" y="{YB + 45}">walk-off {degrees(WALK):.1f}°</text>')
out.append('<text x="175" y="282" text-anchor="middle">calcite</text>')
out.append(f'<text x="15" y="{YB - 12}">light</text>')

# --- Right: index against direction, first quadrant ---
OX, OY, K = 420, 275, 130               # origin and pixels per unit of index


def curve(f):
    return " ".join(f"{OX + K * f(t) * sin(t):.1f},{OY - K * f(t) * cos(t):.1f}"
                    for t in (i * pi / 80 for i in range(41)))


out.append(f'<g fill="none" stroke="{INK}"><path d="M{OX} 35V{OY}H{W - 8}'
           + "".join(f"M{OX} {OY - K * v:.1f}h-4M{OX + K * v:.1f} {OY}v4" for v in (.5, 1, 1.5)) + '"/>')
out.append(f'<polyline points="{curve(lambda t: NO)}" stroke="{RED}" stroke-width="2" '
           f'stroke-dasharray="8 3"/>')
out.append(f'<polyline points="{curve(index)}" stroke="{BLUE}" stroke-width="2"/>')
n45 = index(TH)
kx, ky = OX + K * n45 * sin(TH), OY - K * n45 * cos(TH)
out.append(f'<path d="M{OX} {OY}L{kx:.1f} {ky:.1f}"/>')
out.append(f'<path d="M{OX} {OY - 45}A45 45 0 0 1 {OX + 45 * sin(TH):.1f} {OY - 45 * cos(TH):.1f}"/></g>')
out.append(f'<circle cx="{kx:.1f}" cy="{ky:.1f}" r="4" fill="{BLUE}"/>')
out.append(f'<text x="{OX + 23}" y="{OY - 53}" text-anchor="middle">θ</text>')
out.append(f'<text x="{OX + 78}" y="{OY - 55}">k at 45°</text>')
out.append(f'<text x="{kx - 14:.1f}" y="{ky + 2:.1f}" text-anchor="end" fill="{BLUE}">n = {n45:.3f}</text>')
out.append(f'<text x="{OX + 128}" y="60" fill="{RED}">nₒ = {NO}</text>')
out.append(f'<text x="{OX + K * NE - 8:.1f}" y="{OY - 10}" text-anchor="end" fill="{BLUE}">nₑ = {NE}</text>')
out.append(f'<text x="{OX - 6}" y="24" fill="{GREEN}">optic axis</text>')
for v in (.5, 1, 1.5):
    out.append(f'<text x="{OX - 8}" y="{OY - K * v + 5:.1f}" text-anchor="end">{v:g}</text>')
    out.append(f'<text x="{OX + K * v:.1f}" y="{OY + 19}" text-anchor="middle">{v:g}</text>')
out.append(f'<text x="{OX + 115}" y="{OY + 42}" text-anchor="middle">refractive index</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
