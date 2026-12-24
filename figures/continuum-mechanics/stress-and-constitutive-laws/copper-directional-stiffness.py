"""Stiffness Y(n) of a copper crystal to a pull along n, for n in the (1 -1 0) plane.

That plane contains a cube edge, a body diagonal and a face diagonal. Polar plot: the distance
from the centre is Y in GPa, computed from C11 = 168, C12 = 121, C44 = 75 GPa.
Used by content/continuum-mechanics/stress-and-constitutive-laws/linear-elasticity-and-hookes-law.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/stress-and-constitutive-laws/copper-directional-stiffness.py
"""
from math import atan, cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
C11, C12, C44 = 168.0, 121.0, 75.0
den = (C11 - C12) * (C11 + 2 * C12)
S11, S12 = (C11 + C12) / den, -C12 / den
W, H, CX, CY, K = 660, 370, 250, 185, 0.88


def stiffness(t):
    """Y (GPa) along the direction at the angle t from the face diagonal towards the cube edge."""
    n = (cos(t) / sqrt(2), cos(t) / sqrt(2), sin(t))
    p = n[0]**2 * n[1]**2 + n[1]**2 * n[2]**2 + n[2]**2 * n[0]**2
    return 1 / (S11 - 2 * p * (S11 - S12 - 1 / (2 * C44)))


def P(r, t):
    return f"{CX + K * r * cos(t):.1f} {CY - K * r * sin(t):.1f}"


BODY = atan(1 / sqrt(2))
edge, face, body = stiffness(pi / 2), stiffness(0), stiffness(BODY)
assert abs(edge - 66.68) < .01 and abs(face - 130) < .01 and abs(body - 190.21) < .01
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">']
o.append(f'<path d="M{P(205, 0)}L{P(205, pi)}M{P(190, pi / 2)}L{P(190, -pi / 2)}" stroke-width="0.8"/>')
o.append('<path d="' + "".join(f"M{CX + K * r:.1f} {CY - 4}v8" for r in (50, 100, 150, 200)) + '"/>')
o.append(f'<circle cx="{CX}" cy="{CY}" r="{K * face:.1f}" stroke-dasharray="6 4" stroke-width="1.4"/>')
o.append('<path d="M' + "L".join(P(stiffness(2 * pi * i / 144), 2 * pi * i / 144) for i in range(144))
         + f'z" stroke="{BLUE}" stroke-width="2.4" fill="{BLUE}" fill-opacity="0.08"/>')
for t, r, c in ((pi / 2, edge, RED), (0, face, RED), (BODY, body, RED)):
    o.append(f'<path d="M{P(0, t)}L{P(r, t)}" stroke="{c}" stroke-width="2"/>')
o.append("</g>")
for t, r in ((pi / 2, edge), (0, face), (BODY, body)):
    x, y = P(r, t).split()
    o.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{RED}"/>')
bx, by = (float(v) for v in P(body, BODY).split())
o.append(f'<g fill="{RED}"><text x="{bx + 12:.0f}" y="{by - 4:.0f}">body diagonal: {body:.0f} GPa</text>'
         f'<text x="{CX + K * 205 + 8:.0f}" y="{CY - 10}">face diagonal: {face:.0f} GPa</text>'
         f'<text x="{CX + 8}" y="{CY - K * 155:.0f}">cube edge: {edge:.0f} GPa</text></g>')
for r in (50, 100, 200):
    o.append(f'<text x="{CX + K * r:.0f}" y="{CY + 20}" text-anchor="middle">{r}</text>')
o.append(f'<text x="{CX + K * 205 + 16:.0f}" y="{CY + 20}">GPa</text>')
o.append(f'<path d="M455 318h34" stroke="{INK}" stroke-dasharray="6 4" stroke-width="1.4"/>'
         f'<text x="497" y="322">isotropic solid</text>'
         f'<path d="M455 294h34" stroke="{BLUE}" stroke-width="2.4"/><text x="497" y="298">copper crystal</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
