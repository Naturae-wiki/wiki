"""The BRST operation on the fields and on the one-particle states of a free gauge field.

Left: arrows of s at lowest order in the coupling, with the fields placed by ghost number.
Right: the six states of one quantum of momentum k (four polarizations, ghost, antighost). An arrow
is the action of the charge Q. The state eps with k.eps != 0 goes to the ghost, the antighost goes
to the polarization parallel to k. Two transverse states neither emit nor receive an arrow. The
script checks the dimensions of kernel and image with a 6 x 6 matrix.
Used by content/quantum-field-theory/non-abelian-gauge-theories/brst-symmetry.md.

Writes a small hand-built SVG next to this script; needs numpy for the check.
Run: python figures/quantum-field-theory/non-abelian-gauge-theories/brst-cohomology.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 320

k_up = np.array([5.0, 0.0, 3.0, 4.0])
k_low = k_up * np.array([1, -1, -1, -1])
Q = np.zeros((6, 6))              # basis: eps^0..eps^3, ghost, antighost
Q[4, :4] = k_low                  # Q|eps> = (k.eps)|ghost>
Q[:4, 5] = k_up                   # Q|antighost> = |k>
assert np.allclose(Q @ Q, 0)
rank = np.linalg.matrix_rank(Q)
assert rank == 2 and 6 - rank - rank == 2      # dim ker - dim im = 2


def arrow(x0, y0, x1, y1, color):
    d = np.hypot(x1 - x0, y1 - y0)
    ex, ey = (x1 - x0) / d, (y1 - y0) / d
    bx, by = x1 - 11 * ex, y1 - 11 * ey
    return (f'<path d="M{x0} {y0}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="2"/>'
            f'<path d="M{x1} {y1}L{bx - 5 * ey:.1f} {by + 5 * ex:.1f}L{bx + 5 * ey:.1f} {by - 5 * ex:.1f}z" fill="{color}"/>')


def box(x, y, w, label, color, dash="", sub=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = (f'<rect x="{x - w / 2:.0f}" y="{y - 19}" width="{w}" height="38" rx="5" fill="white" stroke="{color}" stroke-width="2"{d}/>'
         f'<text x="{x}" y="{y + (-1 if sub else 4)}" text-anchor="middle">{label}</text>')
    if sub:
        s += f'<text x="{x}" y="{y + 13}" text-anchor="middle" font-size="10">{sub}</text>'
    return s


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
L, R = (45, 145, 245), (380, 495, 615)
for cols, title in ((L, "fields, lowest order in g"), (R, "states of one quantum of momentum k")):
    o.append(f'<text x="{cols[1]}" y="18" text-anchor="middle">{title}</text>')
    for x, n in zip(cols, ("−1", "0", "+1")):
        o.append(f'<path d="M{x} 34V268" stroke="{INK}" stroke-dasharray="2 5" stroke-width=".8"/>')
        o.append(f'<text x="{x}" y="288" text-anchor="middle">{n}</text>')
    o.append(f'<text x="{cols[1]}" y="308" text-anchor="middle">ghost number</text>')
o.append(f'<path d="M300 30V295" stroke="{INK}"/>')

o += [box(L[1], 80, 56, "A", INK), box(L[2], 80, 56, "∂c", INK), arrow(L[1] + 28, 80, L[2] - 28, 80, RED)]
o += [box(L[0], 160, 56, "c̄", INK), box(L[1], 160, 56, "B", INK), arrow(L[0] + 28, 160, L[1] - 28, 160, RED)]
o += [box(L[2], 235, 56, "c", INK), f'<text x="{(L[0] + L[1]) / 2}" y="239" text-anchor="middle">s² = 0</text>']
o.append(f'<text x="{L[1] + 50}" y="70" text-anchor="middle" fill="{RED}">s</text><text x="{L[0] + 50}" y="150" text-anchor="middle" fill="{RED}">s</text>')

o += [box(R[1], 75, 100, "ε with k·ε ≠ 0", RED, "5 3", "one state"), box(R[2], 75, 72, "ghost", INK), arrow(R[1] + 50, 75, R[2] - 36, 75, RED)]
o += [box(R[0], 145, 78, "antighost", RED, "5 3"), box(R[1], 145, 100, "ε parallel to k", INK, "", "one state, norm 0"), arrow(R[0] + 39, 145, R[1] - 50, 145, RED)]
o += [box(R[1], 225, 100, "transverse", GREEN, "", "two states")]
o.append(f'<rect x="{R[1] - 55}" y="201" width="110" height="48" rx="7" fill="none" stroke="{GREEN}" stroke-width="2"/>')
o.append(f'<rect x="{R[2] - 32}" y="208" width="64" height="36" fill="white"/>')
o.append(f'<text x="{R[2]}" y="222" text-anchor="middle" fill="{GREEN}">physical:</text><text x="{R[2]}" y="237" text-anchor="middle" fill="{GREEN}">no arrow</text>')
o.append(f'<text x="{(R[1] + R[2]) / 2 + 7}" y="66" text-anchor="middle" fill="{RED}">Q</text><text x="{(R[0] + R[1]) / 2 - 6}" y="136" text-anchor="middle" fill="{RED}">Q</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
