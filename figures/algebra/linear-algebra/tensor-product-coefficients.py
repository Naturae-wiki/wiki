"""Coefficient grids of two tensors in a product basis.

Left: the product v (x) w of v = (1, 2) and w = (3, 4, 5). Its coefficients c^ij = v^i w^j fill a
2 x 3 grid whose rows are proportional (rank one). Right: the spin singlet
(up (x) down - down (x) up) / sqrt 2, a 2 x 2 grid of rank two, which is not a product.
Used by content/algebra/linear-algebra/tensor-product.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/linear-algebra/tensor-product-coefficients.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H, CELL = 640, 270, 56

v, w = (1, 2), (3, 4, 5)
prod = [[a * b for b in w] for a in v]
s = 1 / sqrt(2)
singlet = [[0.0, s], [-s, 0.0]]


def rank(m):
    """Rank of a 2 x n matrix: 0, 1 or 2."""
    if all(abs(x) < 1e-12 for row in m for x in row):
        return 0
    minors = [m[0][i] * m[1][j] - m[0][j] * m[1][i]
              for i in range(len(m[0])) for j in range(i + 1, len(m[0]))]
    return 2 if any(abs(x) > 1e-12 for x in minors) else 1


def grid(x0, y0, m, fmt, color):
    """Grid of cells with the coefficient written in each; a zero cell is left blank."""
    out = []
    for i, row in enumerate(m):
        for j, val in enumerate(row):
            x, y = x0 + j * CELL, y0 + i * CELL
            fill = "none" if abs(val) < 1e-12 else color
            op = "" if fill == "none" else ' fill-opacity="0.18"'
            out.append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" fill="{fill}"{op} '
                       f'stroke="{INK}"/>')
            out.append(f'<text x="{x + CELL // 2}" y="{y + CELL // 2 + 5}" text-anchor="middle" '
                       f'font-size="15">{fmt(val)}</text>')
    return out


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# Left: product tensor, with v down the side and w along the top.
X0, Y0 = 110, 90
out.append(f'<text x="{X0 + 84}" y="28" text-anchor="middle" font-size="14">product v ⊗ w</text>')
for j, b in enumerate(w):
    out.append(f'<text x="{X0 + j * CELL + CELL // 2}" y="{Y0 - 14}" text-anchor="middle" '
               f'fill="{BLUE}">{b}</text>')
out.append(f'<text x="{X0 + 84}" y="{Y0 - 36}" text-anchor="middle" fill="{BLUE}">w = (3, 4, 5)</text>')
for i, a in enumerate(v):
    out.append(f'<text x="{X0 - 16}" y="{Y0 + i * CELL + CELL // 2 + 5}" text-anchor="middle" '
               f'fill="{RED}">{a}</text>')
out.append(f'<text x="{X0 - 50}" y="{Y0 + CELL + 5}" text-anchor="middle" fill="{RED}" '
           f'transform="rotate(-90 {X0 - 50} {Y0 + CELL})">v = (1, 2)</text>')
out += grid(X0, Y0, prod, lambda x: f"{x:g}", BLUE)
ratio = prod[1][0] / prod[0][0]
out.append(f'<path d="M{X0 + 3 * CELL + 10} {Y0 + CELL // 2}c20 0 20 {CELL} 0 {CELL}" fill="none" '
           f'stroke="{GREEN}" stroke-dasharray="4 3"/>')
out.append(f'<text x="{X0 + 3 * CELL + 30}" y="{Y0 + CELL + 5}" fill="{GREEN}">× {ratio:g}</text>')
out.append(f'<text x="{X0 + 84}" y="{Y0 + 2 * CELL + 30}" text-anchor="middle">'
           f'rows proportional: rank {rank(prod)}</text>')

# Right: singlet.
X1, Y1 = 440, 90
out.append(f'<text x="{X1 + CELL}" y="28" text-anchor="middle" font-size="14">singlet</text>')
for j, lab in enumerate(("↑", "↓")):
    out.append(f'<text x="{X1 + j * CELL + CELL // 2}" y="{Y1 - 14}" text-anchor="middle" '
               f'font-size="16">{lab}</text>')
    out.append(f'<text x="{X1 - 16}" y="{Y1 + j * CELL + CELL // 2 + 6}" text-anchor="middle" '
               f'font-size="16">{lab}</text>')
out += grid(X1, Y1, singlet, lambda x: "" if abs(x) < 1e-12 else ("1/√2" if x > 0 else "−1/√2"), OCHRE)
det = singlet[0][0] * singlet[1][1] - singlet[0][1] * singlet[1][0]
out.append(f'<text x="{X1 + CELL}" y="{Y1 + 2 * CELL + 30}" text-anchor="middle">'
           f'determinant {det:g}: rank {rank(singlet)}</text>')
out.append(f'<text x="{X1 + CELL}" y="{Y1 + 2 * CELL + 50}" text-anchor="middle">'
           f'not a product (entangled)</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
