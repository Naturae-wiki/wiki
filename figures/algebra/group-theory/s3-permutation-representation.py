"""The permutation representation of S3 on R^3, seen looking down the line through (1, 1, 1).

That line is invariant (every permutation fixes (1, 1, 1)); it carries the trivial
representation and points at the viewer. Perpendicular to it is the plane x + y + z = 0,
into which the three basis vectors e1, e2, e3 project as three arrows 120 degrees apart.
Permuting the axes rotates or reflects this star: the 3-cycle (1 2 3) turns it by 120 degrees,
and the swap (1 2) reflects it in the dashed line through the image of e3. The orthonormal
basis u1 = (e1 - e2)/sqrt 2, u2 = (e1 + e2 - 2 e3)/sqrt 6 of the plane is drawn as well.
Used by content/algebra/group-theory/group-representations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/group-theory/s3-permutation-representation.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 600, 360
CX, CY, SCALE = 210, 190, 170

U1 = (1 / sqrt(2), -1 / sqrt(2), 0.0)
U2 = (1 / sqrt(6), 1 / sqrt(6), -2 / sqrt(6))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def proj(v):
    """Coordinates of the projection of v on the plane, in the basis u1, u2."""
    return dot(v, U1), dot(v, U2)


def px(c):
    return round(CX + SCALE * c[0]), round(CY - SCALE * c[1])


def arrow(c, color, dash="", width=3):
    x1, y1 = px(c)
    L = sqrt((x1 - CX) ** 2 + (y1 - CY) ** 2)
    ux, uy = (x1 - CX) / L, (y1 - CY) / L
    hx, hy = x1 - 12 * ux, y1 - 12 * uy
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{CX} {CY}L{round(hx)} {round(hy)}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<path d="M{x1} {y1}L{round(hx - 5 * uy)} {round(hy + 5 * ux)}'
            f'L{round(hx + 5 * uy)} {round(hy - 5 * ux)}Z" fill="{color}"/>')


basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
imgs = [proj(e) for e in basis]
# The three projections are 120 degrees apart and of equal length sqrt(2/3).
assert all(abs(sqrt(a * a + b * b) - sqrt(2 / 3)) < 1e-12 for a, b in imgs)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# mirror line of the swap (1 2): the line along u2
top, bot = px((0, 0.95)), px((0, -0.95))
out.append(f'<path d="M{top[0]} {top[1]}L{bot[0]} {bot[1]}" stroke="{GREEN}" stroke-width="1.5" '
           f'stroke-dasharray="7 5"/>')
out.append(f'<text x="{top[0] + 8}" y="{top[1] + 12}" fill="{GREEN}">mirror of (1 2)</text>')
# triangle joining the tips
tri = " ".join(f"{x},{y}" for x, y in map(px, imgs))
out.append(f'<polygon points="{tri}" fill="{OCHRE}" fill-opacity="0.12" stroke="{OCHRE}"/>')
labels = ("e₁", "e₂", "e₃")
offs = ((10, -6), (-34, -6), (8, 18))
for c, lab, (dx, dy) in zip(imgs, labels, offs):
    out.append(arrow(c, RED))
    x, y = px(c)
    out.append(f'<text x="{x + dx}" y="{y + dy}" fill="{RED}" font-size="15">{lab}</text>')
# orthonormal basis of the plane, shorter, dashed
for c, lab, (dx, dy) in (((0.45, 0), "u₁", (4, 18)), ((0, 0.45), "u₂", (-26, 4))):
    out.append(arrow(c, BLUE, "5 3", 2))
    x, y = px(c)
    out.append(f'<text x="{x + dx}" y="{y + dy}" fill="{BLUE}">{lab}</text>')
# (1,1,1) pointing at the viewer
out.append(f'<circle cx="{CX}" cy="{CY}" r="8" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
           f'<circle cx="{CX}" cy="{CY}" r="2.5" fill="{INK}"/>')
# legend
L = 400
out.append(f'<circle cx="{L + 8}" cy="66" r="8" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
           f'<circle cx="{L + 8}" cy="66" r="2.5" fill="{INK}"/>')
out.append(f'<text x="{L + 24}" y="62">line of (1, 1, 1),</text>')
out.append(f'<text x="{L + 24}" y="78">towards the viewer:</text>')
out.append(f'<text x="{L + 24}" y="94">trivial representation</text>')
out.append(f'<path d="M{L} 130H{L + 18}" stroke="{RED}" stroke-width="3"/>')
out.append(f'<text x="{L + 24}" y="126">axes projected on</text>')
out.append(f'<text x="{L + 24}" y="142">x + y + z = 0</text>')
out.append(f'<path d="M{L} 176H{L + 18}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 3"/>')
out.append(f'<text x="{L + 24}" y="180">basis u₁, u₂ of the plane:</text>')
out.append(f'<text x="{L + 24}" y="196">two-dimensional irrep</text>')
out.append(f'<text x="{L}" y="240">(1 2 3): turn by 120°</text>')
out.append(f'<text x="{L}" y="260">(1 2): reflect in the</text>')
out.append(f'<text x="{L}" y="276">dashed line</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
