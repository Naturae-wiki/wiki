"""Bound current from a grid of small current loops: uniform and increasing magnetization.

The magnetization points out of the page, so each cell carries a counterclockwise current equal to
its M. On a side shared by two cells the currents subtract. Left: equal cells, only the outline
keeps a current. Right: M grows to the right; the net upward current on each vertical line is
computed by adding the two sides that meet there.
Used by content/electromagnetism/fields-in-matter/magnetization.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/fields-in-matter/bound-current-from-loops.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 700, 330
CELL = 58
GROW = [1, 2, 3, 4]


def net_up(m):
    """Net upward current on each vertical line: right side of one cell minus left side of the next."""
    return [a - b for a, b in zip([0] + m, m + [0])]


def head(x, y, ux, uy, color, s=7):
    """Arrowhead with its tip at (x, y) pointing along (ux, uy)."""
    bx, by = x - s * ux, y - s * uy
    k = 0.55 * s
    return (f'<polygon points="{x:g},{y:g} {bx - k * uy:g},{by + k * ux:g} '
            f'{bx + k * uy:g},{by - k * ux:g}" fill="{color}"/>')


def loop(x, y, width):
    """Counterclockwise current inside the cell with top left corner (x, y)."""
    a, b = 8, CELL - 16
    mid = CELL / 2
    s = 6 + width
    return (f'<rect x="{x + a}" y="{y + a}" width="{b}" height="{b}" rx="8" fill="none" '
            f'stroke="{BLUE}" stroke-width="{width}"/>'
            + head(x + a + b, y + mid - s / 2, 0, -1, BLUE, s) + head(x + a, y + mid + s / 2, 0, 1, BLUE, s)
            + head(x + mid - s / 2, y + a, -1, 0, BLUE, s) + head(x + mid + s / 2, y + a + b, 1, 0, BLUE, s))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="14" fill="{INK}" text-anchor="middle">']
# Left: uniform magnetization
x0, y0, nx, ny = 40, 62, 4, 3
w, h = nx * CELL, ny * CELL
out.append(f'<text x="{x0 + w / 2}" y="28">uniform M, out of the page</text>')
for i in range(nx):
    for j in range(ny):
        out.append(loop(x0 + i * CELL, y0 + j * CELL, 1.6))
out.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="{RED}" stroke-width="4"/>')
out += [head(x0 + w, y0 + h / 2 - 8, 0, -1, RED, 15), head(x0, y0 + h / 2 + 8, 0, 1, RED, 15),
        head(x0 + w / 2 - 8, y0, -1, 0, RED, 15), head(x0 + w / 2 + 8, y0 + h, 1, 0, RED, 15)]
out.append(f'<text x="{x0 + w / 2}" y="{y0 + h + 32}" fill="{RED}">only the outline keeps a current</text>')
out.append(f'<text x="{x0 + w / 2}" y="{y0 + h + 54}">sides shared by two cells cancel</text>')
# Right: magnetization growing to the right
x0, y0 = 405, 62
q = net_up(GROW)
assert sum(q) == 0
out.append(f'<text x="{x0 + 2 * CELL}" y="28">M growing to the right</text>')
for i, m in enumerate(GROW):
    out.append(loop(x0 + i * CELL, y0, 0.8 + 0.8 * m))
    out.append(f'<text x="{x0 + (i + 0.5) * CELL}" y="{y0 + CELL / 2 + 5}">{m}</text>')
yz, unit = 232, 17
out.append(f'<path d="M{x0 - 18} {yz}H{x0 + 4 * CELL + 18}" stroke="{INK}"/>')
for i, v in enumerate(q):
    x = x0 + i * CELL
    sgn = 1 if v > 0 else -1
    tip = yz - unit * v
    out.append(f'<path d="M{x} {y0 + CELL + 6}V{yz}" stroke="{INK}" stroke-dasharray="2 4" stroke-opacity=".5"/>'
               if v < 0 else "")
    out.append(f'<path d="M{x} {yz}V{tip + 9 * sgn:g}" stroke="{RED}" stroke-width="4"/>')
    out.append(head(x, tip, 0, -sgn, RED, 12))
    ty = tip + 17 if v < 0 else tip + 22
    out.append(f'<text x="{x + (0 if v < 0 else 20)}" y="{ty}" fill="{RED}">{"+" if v > 0 else "−"}{abs(v)}</text>')
out.append(f'<text x="{x0 + 2 * CELL}" y="{yz + 62}">net current on each vertical line,</text>')
out.append(f'<text x="{x0 + 2 * CELL}" y="{yz + 81}">upwards positive: the sum is zero</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o for o in out if o) + "\n", encoding="utf-8")
