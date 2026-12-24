"""Splitting a two-index Cartesian tensor into spherical tensors of rank 0, 1 and 2.

The example is the dyadic T_ij = a_i b_j of the unit vectors a = x and b = y. It is the sum of
a trace part (a . b / 3) delta_ij, an antisymmetric part (a_i b_j - a_j b_i) / 2, which carries
the vector a x b, and a symmetric traceless part. These have 1, 3 and 5 independent
components, the dimensions of rank 0, 1 and 2, so 9 = 1 + 3 + 5. Shading marks the
non-zero entries; the numbers are exact.
Used by content/quantum-mechanics/angular-momentum/tensor-operators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/angular-momentum/cartesian-tensor-decomposition.py
"""
from fractions import Fraction
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 230
CELL = 34
TOP = 70

a, b = (1, 0, 0), (0, 1, 0)
dot = sum(x * y for x, y in zip(a, b))
full = [[Fraction(a[i] * b[j]) for j in range(3)] for i in range(3)]
trace = [[Fraction(dot, 3) if i == j else Fraction(0) for j in range(3)] for i in range(3)]
anti = [[Fraction(a[i] * b[j] - a[j] * b[i], 2) for j in range(3)] for i in range(3)]
sym = [[full[i][j] - trace[i][j] - anti[i][j] for j in range(3)] for i in range(3)]
assert all(full[i][j] == trace[i][j] + anti[i][j] + sym[i][j] for i in range(3) for j in range(3))
assert sum(sym[i][i] for i in range(3)) == 0

MATRICES = [  # matrix, title, subtitle, colour
    (full, "a\u1d62 b\u2c7c", "9 components", INK),
    (trace, "trace part", "rank 0: 1", OCHRE),
    (anti, "antisymmetric", "rank 1: 3", BLUE),
    (sym, "symmetric traceless", "rank 2: 5", RED),
]


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def fmt(q):
    if q == 0:
        return "0"
    s = f"{abs(q.numerator)}" if q.denominator == 1 else f"{abs(q.numerator)}/{q.denominator}"
    return ("\u2212" if q < 0 else "") + s


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
x = 30
for k, (m, title, sub, colour) in enumerate(MATRICES):
    parts.append(text(x + 1.5 * CELL, TOP - 30, title, colour, 13))
    for i in range(3):
        for j in range(3):
            cx, cy = x + j * CELL, TOP + i * CELL
            fill = colour if m[i][j] != 0 else "none"
            parts.append(f'<rect x="{cx}" y="{cy}" width="{CELL}" height="{CELL}" fill="{fill}" '
                         f'fill-opacity="0.15" stroke="{colour}" stroke-width="1.2"/>')
            parts.append(text(cx + CELL / 2, cy + CELL / 2 + 4, fmt(m[i][j]), colour, 12))
    parts.append(text(x + 1.5 * CELL, TOP + 3 * CELL + 24, sub, colour, 12))
    if k < 3:
        parts.append(text(x + 3 * CELL + 28, TOP + 1.5 * CELL + 6, "=" if k == 0 else "+", INK, 20))
    x += 3 * CELL + 56
parts.append(text(W / 2, H - 14, "rows and columns are x, y, z; example: a along x, b along y (unit vectors)", INK, 12))
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
