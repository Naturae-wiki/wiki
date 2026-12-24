"""Plane small strain with eps11 = 400e-6, eps22 = -100e-6, eps12 = 350e-6 (the rosette example).

Left: a unit square before and after the strain (displacements enlarged 500 times, no rotation).
Right: elongation of a fibre against its direction, with the three gauge readings and the
principal strains, computed here.
Used by content/continuum-mechanics/continuum-kinematics/strain-tensor.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/continuum-kinematics/strain-components-and-directions.py
"""
from math import atan2, cos, degrees, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
E11, E22, E12 = 400.0, -100.0, 350.0  # in units of 1e-6
SCALE = 500e-6                        # enlargement 500 times 1e-6
W, H = 680, 320


def eps(deg):
    """Elongation (1e-6) of a fibre at the angle deg from x1."""
    t = radians(deg)
    return E11 * cos(t) ** 2 + E22 * sin(t) ** 2 + 2 * E12 * sin(t) * cos(t)


mean, radius = (E11 + E22) / 2, hypot((E11 - E22) / 2, E12)
theta = degrees(atan2(E12, (E11 - E22) / 2)) / 2
assert abs(eps(theta) - mean - radius) < 1e-9 and abs(eps(theta + 90) - mean + radius) < 1e-9

S, OX, OY = 165, 46, 262


def P(x, y):
    """Deformed position of the material point (x, y), in pixels."""
    u, v = (E11 * x + E12 * y) * SCALE, (E12 * x + E22 * y) * SCALE
    return OX + S * (x + u), OY - S * (y + v)


def gx(d):
    return 370 + d / 180 * 285


def gy(e):
    return 155 - e * 0.18


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">',
     f'<path d="M{OX} {OY}h{S}v{-S}h{-S}z" stroke-dasharray="2 3"/>']
quad = "L".join(f"{x:.1f} {y:.1f}" for x, y in (P(0, 0), P(1, 0), P(1, 1), P(0, 1)))
o.append(f'<path d="M{quad}z" stroke="{BLUE}" stroke-width="2.2" stroke-linejoin="round"/>')
# closing angles at the origin
bx, by = P(1, 0)
cx, cy = P(0, 1)
o.append(f'<path d="M{OX + 120} {OY}A120 120 0 0 0 {OX + 120 * cos(atan2(OY - by, bx - OX)):.1f} '
         f'{OY - 120 * sin(atan2(OY - by, bx - OX)):.1f}" stroke="{RED}" stroke-width="2"/>')
o.append(f'<path d="M{OX} {OY - 120}A120 120 0 0 1 {OX + 120 * sin(atan2(cx - OX, OY - cy)):.1f} '
         f'{OY - 120 * cos(atan2(cx - OX, OY - cy)):.1f}" stroke="{RED}" stroke-width="2"/>')
# graph
o.append(f'<path d="M{gx(0)} 30V{gy(-400):.0f}H{gx(180)}M{gx(0)} {gy(0)}H{gx(180)}"/>')
o.append('<path d="' + "".join(f"M{gx(d):.1f} {gy(-400):.0f}v5" for d in (0, 45, 90, 135, 180))
         + "".join(f"M{gx(0)} {gy(e):.1f}h-5" for e in range(-400, 601, 200)) + '"/>')
o.append('<polyline points="' + " ".join(f"{gx(d):.1f},{gy(eps(d)):.1f}" for d in range(0, 181, 5))
         + f'" stroke="{BLUE}" stroke-width="2.2"/>')
o.append(f'<path d="M{gx(theta):.1f} {gy(0)}V{gy(eps(theta)):.1f}M{gx(theta + 90):.1f} {gy(0)}'
         f'V{gy(eps(theta + 90)):.1f}" stroke="{RED}" stroke-dasharray="5 3"/>')
o.append("</g>")
for d in (0, 45, 90):
    o.append(f'<circle cx="{gx(d):.1f}" cy="{gy(eps(d)):.1f}" r="4.5"/>')
o.append(f'<g text-anchor="middle"><text x="{gx(90):.0f}" y="296">direction of the fibre '
         f'(degrees from x₁)</text>')
for d in (0, 45, 90, 135, 180):
    o.append(f'<text x="{gx(d):.1f}" y="{gy(-400) + 22:.0f}">{d}</text>')
o.append("</g>")
o.append('<g text-anchor="end">')
for e in range(-400, 601, 200):
    o.append(f'<text x="{gx(0) - 9}" y="{gy(e) + 4.5:.1f}">{str(e).replace("-", "−")}</text>')
o.append("</g>")
o.append(f'<text x="{gx(0) - 40}" y="20">elongation, in millionths</text>')
o.append(f'<g fill="{RED}"><text x="{gx(theta) + 38:.1f}" y="{gy(mean + radius) + 1:.1f}">+{mean + radius:.0f}'
         f' at {theta:.1f}°</text>')
o.append(f'<text x="{gx(theta + 90):.1f}" y="{gy(mean - radius) + 17:.1f}" text-anchor="middle">'
         f'−{radius - mean:.0f} at {theta + 90:.1f}°</text>')
o.append(f'<text x="{OX + 128}" y="{OY - 5}">{it("ε")}₁₂</text>'
         f'<text x="{OX + 2}" y="{OY - 126}">{it("ε")}₁₂</text></g>')
o.append(f'<text x="{OX + S + 4}" y="{OY + 17}">{it("x")}₁</text><text x="{OX - 22}" y="{OY - S + 6}">'
         f'{it("x")}₂</text>')
o.append(f'<text x="{OX - 30}" y="20">displacements × 500</text>')
o.append(f'<text x="{OX}" y="296">dotted: before strain</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
