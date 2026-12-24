"""Counting the generators of SU(N) on the entries of an N x N matrix, for N = 5.

Left: a traceless Hermitian 5 x 5 matrix. Each pair of entries (j, k) and (k, j) with j < k is
one complex number, so it carries two generators (a symmetric and an antisymmetric one); the
diagonal carries N real numbers with one condition, trace zero. Right: the same 24 generators
split by the blocks 3 + 2: the subgroup SU(3) x SU(2) x U(1) and the 12 generators that mix the
two blocks. All counts are computed below.
Used by content/algebra/lie-groups-and-lie-algebras/sun-groups.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/sun-generator-count.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
N, A, B = 5, 3, 2            # SU(5) and its blocks 3 + 2
C = 34                       # cell size in pixels
GY = 40                      # top of both grids
GL, GR = 16, 334             # left edge of the left and right grid

pairs = N * (N - 1) // 2                 # entries above the diagonal
off_diagonal = 2 * pairs                 # symmetric + antisymmetric generators
diagonal = N - 1                         # traceless diagonal generators (the rank)
total = off_diagonal + diagonal
assert total == N * N - 1
su_a, su_b, mixed, u1 = A * A - 1, B * B - 1, 2 * A * B, 1
assert su_a + su_b + mixed + u1 == total


def cell(gx, row, col, fill, opacity):
    return (f'<rect x="{gx + col * C}" y="{GY + row * C}" width="{C}" height="{C}" '
            f'fill="{fill}" fill-opacity="{opacity}" stroke="{INK}" stroke-width="0.8"/>')


def label(gx, row, col, text, color=INK):
    return (f'<text x="{gx + col * C + C // 2}" y="{GY + row * C + C // 2 + 4}" fill="{color}" '
            f'text-anchor="middle">{text}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

# --- Left: type of each entry ---
for r in range(N):
    for c in range(N):
        if r == c:
            out.append(cell(GL, r, c, OCHRE, "0.45") + label(GL, r, c, "d"))
        elif r < c:
            out.append(cell(GL, r, c, BLUE, "0.3") + label(GL, r, c, "z"))
        else:
            out.append(cell(GL, r, c, BLUE, "0.08") + label(GL, r, c, "z*"))
tx = GL + N * C + 14
out.append(f'<text x="{tx}" y="{GY + 14}">{pairs} complex z above</text>')
out.append(f'<text x="{tx}" y="{GY + 30}">the diagonal:</text>')
out.append(f'<text x="{tx}" y="{GY + 46}" fill="{BLUE}">2 × {pairs} = {off_diagonal}</text>')
out.append(f'<text x="{tx}" y="{GY + 84}">{N} real d with</text>')
out.append(f'<text x="{tx}" y="{GY + 100}">trace zero:</text>')
out.append(f'<text x="{tx}" y="{GY + 116}" fill="{OCHRE}">{N} − 1 = {diagonal}</text>')
out.append(f'<text x="{tx}" y="{GY + 154}">total</text>')
out.append(f'<text x="{tx}" y="{GY + 170}">{off_diagonal} + {diagonal} = {total}</text>')
out.append(f'<text x="{GL + N * C // 2}" y="{GY + N * C + 24}" text-anchor="middle">'
           f'traceless Hermitian {N} × {N}</text>')
out.append(f'<text x="{GL + N * C // 2}" y="{GY + N * C + 42}" text-anchor="middle">'
           f'{N}² − 1 = {total} generators, rank {diagonal}</text>')

# --- Right: blocks 3 + 2 ---
out.append(f'<rect x="{GR}" y="{GY}" width="{A * C}" height="{A * C}" fill="{BLUE}" '
           f'fill-opacity="0.3" stroke="{INK}" stroke-width="0.8"/>')
out.append(f'<rect x="{GR + A * C}" y="{GY + A * C}" width="{B * C}" height="{B * C}" '
           f'fill="{GREEN}" fill-opacity="0.35" stroke="{INK}" stroke-width="0.8"/>')
for r in range(N):
    for c in range(N):
        if (r < A) != (c < A):
            out.append(cell(GR, r, c, RED, "0.12") + label(GR, r, c, "×", RED))
out.append(f'<path d="M{GR + A * C} {GY}v{N * C}M{GR} {GY + A * C}h{N * C}" stroke="{INK}" '
           f'stroke-width="2.5"/>')
out.append(label(GR, 1, 1, f"SU({A})"))
out.append(f'<text x="{GR + A * C + C}" y="{GY + A * C + C + 4}" text-anchor="middle">SU({B})</text>')
tx = GR + N * C + 14
out.append(f'<text x="{tx}" y="{GY + 14}" fill="{BLUE}">SU({A}) block: {su_a}</text>')
out.append(f'<text x="{tx}" y="{GY + 46}" fill="{GREEN}">SU({B}) block: {su_b}</text>')
out.append(f'<text x="{tx}" y="{GY + 78}">U(1), diagonal: {u1}</text>')
out.append(f'<text x="{tx}" y="{GY + 110}" fill="{RED}">mixing (×): {mixed}</text>')
out.append(f'<text x="{tx}" y="{GY + 154}">total</text>')
out.append(f'<text x="{tx}" y="{GY + 170}">{su_a} + {su_b} + {u1} + {mixed} = {total}</text>')
out.append(f'<text x="{GR + N * C // 2}" y="{GY + N * C + 24}" text-anchor="middle">'
           f'the same {total} generators,</text>')
out.append(f'<text x="{GR + N * C // 2}" y="{GY + N * C + 42}" text-anchor="middle">'
           f'split by the blocks {A} + {B}</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
