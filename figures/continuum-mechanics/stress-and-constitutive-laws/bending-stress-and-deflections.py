"""Beam bending: stress over a section, and the shapes of four loaded beams.

Left: a piece of a beam bent into an arc, with the longitudinal stress on its right-hand section
(tension on the convex upper side). Right: Euler-Bernoulli deflections in units of
W L^3 / (Y I), for the same total load W.
Used by content/continuum-mechanics/stress-and-constitutive-laws/beam-bending.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/stress-and-constitutive-laws/bending-stress-and-deflections.py
"""
from math import cos, radians, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 340


def cant_end(s):
    return s * s * (3 - s) / 6


def cant_uni(s):
    return s * s * (s * s - 4 * s + 6) / 24


def supp_mid(s):
    s = min(s, 1 - s)
    return s * (3 - 4 * s * s) / 48


def supp_uni(s):
    return s * (1 - 2 * s * s + s ** 3) / 24


assert abs(cant_end(1) - 1 / 3) < 1e-12 and abs(cant_uni(1) - 1 / 8) < 1e-12
assert abs(supp_mid(.5) - 1 / 48) < 1e-12 and abs(supp_uni(.5) - 5 / 384) < 1e-12

R, CX, CY, HALF, PHI = 260, 130, 390, 42, 21  # radius of the axis, centre, half depth, half angle


def P(r, deg):
    a = radians(deg)
    return CX + r * sin(a), CY - r * cos(a)


def arc(r, a=-PHI, b=PHI):
    (x1, y1), (x2, y2) = P(r, a), P(r, b)
    return f"M{x1:.1f} {y1:.1f}A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}"


def arrow(x1, y1, x2, y2, c, w=2):
    L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2 - 5 * ux:.1f} {y2 - 5 * uy:.1f}" stroke="{c}" stroke-width="{w}"/>'
            f'<path d="M{x2:.1f} {y2:.1f}L{x2 - 9 * ux - 4 * uy:.1f} {y2 - 9 * uy + 4 * ux:.1f}'
            f'L{x2 - 9 * ux + 4 * uy:.1f} {y2 - 9 * uy - 4 * ux:.1f}z" fill="{c}"/>')


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">',
     f'<path d="{arc(R + HALF)}{arc(R - HALF)}" stroke-width="2"/>',
     f'<path d="{arc(R)}" stroke-dasharray="7 4"/>', '<path d="']
for d in (-PHI, -PHI / 2, 0, PHI / 2, PHI):
    (x1, y1), (x2, y2) = P(R - HALF, d), P(R + HALF, d)
    o[-1] += f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}"
o[-1] += '" stroke-width="1"/>'
o.append("</g>")
for e in (-HALF, -HALF * 2 / 3, -HALF / 3, HALF / 3, HALF * 2 / 3, HALF):
    x, y = P(R + e, PHI)
    L = 1.0 * abs(e)
    dx, dy = L * cos(radians(PHI)), L * sin(radians(PHI))
    o.append(arrow(x, y, x + dx, y + dy, RED) if e > 0 else arrow(x + dx, y + dy, x, y, BLUE))
o.append(f'<text x="20" y="70" fill="{RED}">stretched fibres pull</text>'
         f'<text x="60" y="206" fill="{BLUE}">shortened fibres push</text>'
         f'<text x="20" y="240">dashed: neutral axis</text>')

X0, LEN, S = 340, 270, 260


def beam(f, y0, scale, c, dash):
    pts = " ".join(f"{X0 + LEN * i / 40:.1f},{y0 + scale * f(i / 40):.1f}" for i in range(41))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.4"{d}/>'


yA, yB = 50, 232
o.append(f'<path d="M{X0} {yA}h{LEN}M{X0} {yB}h{LEN}" stroke="{INK}" stroke-dasharray="1 4"/>')
o.append(f'<path d="M{X0} {yA - 20}v40' + "".join(f"M{X0} {yA - 16 + 8 * i}l-9 7" for i in range(5))
         + f'" stroke="{INK}" stroke-width="1.6"/>')
for x in (X0, X0 + LEN):
    o.append(f'<path d="M{x} {yB + 2}l-7 13h14z" fill="none" stroke="{INK}" stroke-width="1.4"/>')
o.append(beam(cant_end, yA, S, RED, "") + beam(cant_uni, yA, S, BLUE, "8 4"))
o.append(beam(supp_mid, yB, 8 * S, RED, "") + beam(supp_uni, yB, 8 * S, BLUE, "8 4"))
o.append(f'<text x="{X0 + LEN + 8}" y="{yA + S / 3 + 4:.0f}" fill="{RED}">0.333</text>'
         f'<text x="{X0 + LEN + 8}" y="{yA + S / 8 + 5:.0f}" fill="{BLUE}">0.125</text>'
         f'<text x="{X0 + LEN / 2:.0f}" y="{yB + 8 * S / 48 + 18:.0f}" fill="{RED}" text-anchor="middle">0.0208</text>'
         f'<text x="{X0 + LEN / 2:.0f}" y="{yB + 8 * S * 5 / 384 - 7:.0f}" fill="{BLUE}" text-anchor="middle">0.0130</text>')
o.append(f'<text x="{X0 - 9}" y="20">cantilever</text><text x="{X0 - 9}" y="{yB - 16}">two supports (scale × 8)</text>')
o.append(f'<path d="M{X0 - 9} 316h28" stroke="{RED}" stroke-width="2.4"/><text x="{X0 + 25}" y="320">force at one point</text>'
         f'<path d="M{X0 + 164} 316h28" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="8 4"/>'
         f'<text x="{X0 + 198}" y="320">uniform load</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
