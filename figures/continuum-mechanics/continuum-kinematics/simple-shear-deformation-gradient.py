"""Simple shear x1 = X1 + gamma X2, x2 = X2 with gamma = 0.5, acting on a unit square of material.

Left: the reference configuration, a unit square with a grid of material lines and its two
diagonals. Right: the current configuration. Every material line stays straight (the deformation
is homogeneous); the square becomes a parallelogram of the same area (J = det F = 1). The
diagonal along (1, 1) is stretched by 1.275 and the one along (1, -1) shortened to 0.791, values
computed here from C = F^T F.
Used by content/continuum-mechanics/continuum-kinematics/deformation-gradient.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/continuum-mechanics/continuum-kinematics/simple-shear-deformation-gradient.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
GAMMA = 0.5
F = ((1.0, GAMMA), (0.0, 1.0))
W, H = 640, 290
S = 150                         # pixels per unit length
ORIG = ((50, 230), (330, 230))  # pixel position of the origin in the left and right panels
NGRID = 4                       # grid lines per side


def apply(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


def stretch(N):
    """Length ratio of a material segment along unit vector N: sqrt(N . C N), C = F^T F."""
    Fn = apply(F, N)
    return sqrt(Fn[0] ** 2 + Fn[1] ** 2)


det = F[0][0] * F[1][1] - F[0][1] * F[1][0]
lam_d = stretch((1 / sqrt(2), 1 / sqrt(2)))
lam_a = stretch((1 / sqrt(2), -1 / sqrt(2)))
assert abs(det - 1) < 1e-12 and abs(lam_d - 1.2748) < 1e-4 and abs(lam_a - 0.7906) < 1e-4


def P(panel, X, deformed):
    """Material point X -> pixel, in the reference (left) or current (right) panel."""
    x = apply(F, X) if deformed else X
    ox, oy = ORIG[panel]
    return f"{round(ox + S * x[0])} {round(oy - S * x[1])}"


def seg(panel, A, B, deformed):
    return f"M{P(panel, A, deformed)}L{P(panel, B, deformed)}"


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">']
for panel, deformed in ((0, False), (1, True)):
    grid = ""
    for i in range(1, NGRID):
        u = i / NGRID
        grid += seg(panel, (u, 0), (u, 1), deformed) + seg(panel, (0, u), (1, u), deformed)
    out.append(f'<path d="{grid}" stroke-width="0.6" stroke-opacity="0.6"/>')
    box = (seg(panel, (0, 0), (1, 0), deformed) + seg(panel, (1, 0), (1, 1), deformed)
           + seg(panel, (1, 1), (0, 1), deformed) + seg(panel, (0, 1), (0, 0), deformed))
    out.append(f'<path d="{box}" stroke-width="1.8"/>')
    out.append(f'<path d="{seg(panel, (0, 0), (1, 1), deformed)}" stroke="{RED}" stroke-width="2.4"/>')
    out.append(f'<path d="{seg(panel, (1, 0), (0, 1), deformed)}" stroke="{BLUE}" stroke-width="2.4" '
               f'stroke-dasharray="7 4"/>')
    ox, oy = ORIG[panel]
    out.append(f'<path d="M{ox} {oy}h{round(S * (1 + GAMMA)) + 40 if panel else S + 40}M{ox} {oy}v-{S + 30}" '
               f'stroke-width="0.8"/>')
# the reference square drawn faintly on the right, for comparison
ref = (seg(1, (0, 0), (1, 0), False) + seg(1, (1, 0), (1, 1), False)
       + seg(1, (1, 1), (0, 1), False))
out.append(f'<path d="{ref}" stroke-dasharray="2 3" stroke-width="1"/>')
out.append("</g>")
# arrow between panels
out.append(f'<path d="M232 140h46" stroke="{INK}" stroke-width="1.5" fill="none"/>'
           f'<path d="M280 140l-9 -5v10z" fill="{INK}"/>')
out.append(f'<text x="236" y="130">{it("F")}</text>')
ox0, oy0 = ORIG[0]
ox1, oy1 = ORIG[1]
out.append(f'<text x="{ox0 + S + 46}" y="{oy0 + 4}">{it("X")}₁</text>')
out.append(f'<text x="{ox0 - 6}" y="{oy0 - S - 36}">{it("X")}₂</text>')
out.append(f'<text x="{ox1 + round(S * (1 + GAMMA)) + 46}" y="{oy1 + 4}">{it("x")}₁</text>')
out.append(f'<text x="{ox1 - 6}" y="{oy1 - S - 36}">{it("x")}₂</text>')
out.append(f'<text x="{ox0}" y="{oy0 + 22}">reference configuration</text>')
out.append(f'<text x="{ox1}" y="{oy1 + 22}">current configuration, {it("γ")} = {GAMMA:g}</text>')
out.append(f'<text x="{ox0 + 6}" y="{oy0 + 40}">dotted: the reference square; area unchanged, '
           f'{it("J")} = {det:g}</text>')
# stretch labels, beside the upper ends of the deformed diagonals
out.append(f'<text x="{ox1 + round(S * 1.5) + 8}" y="{oy1 - S + 4}" fill="{RED}">'
           f'×{lam_d:.3f}</text>')
out.append(f'<text x="{ox1 + round(S * 0.5) - 62}" y="{oy1 - S - 8}" fill="{BLUE}">'
           f'×{lam_a:.3f}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
