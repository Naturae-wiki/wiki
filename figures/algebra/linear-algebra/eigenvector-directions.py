"""Which vectors keep their direction under A = [[4, 1], [2, 3]].

Four vectors (solid blue) and their images under A (dashed red). The two basis vectors are turned
as well as stretched; the two eigenvectors (1, 1) and (1, -2) stay on their own lines through the
origin (grey dash-dot, eigenvalue written beside each), stretched by the eigenvalues 5 and 2.
Used by content/algebra/linear-algebra/eigenvalues-and-eigenvectors.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/linear-algebra/eigenvector-directions.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
A = ((4, 1), (2, 3))
S = 38                       # pixels per unit
X0, Y0 = 90, 250             # pixel position of the origin
XMIN, XMAX, YMIN, YMAX = -1.5, 6.5, -4.5, 5.6
W, H = 420, 492
# vector, label of v, label of A v, label offsets (dx, dy) for v and for A v
VECS = [((1, 0), "e₁", "Ae₁", (4, 16), (6, 4)),
        ((0, 1), "e₂", "Ae₂", (-22, 0), (-14, -8)),
        ((1, 1), "v₁", "Av₁ = 5v₁", (6, -2), (6, -6)),
        ((1, -2), "v₂", "Av₂ = 2v₂", (8, 4), (8, 6))]


def apply(v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


def px(x, y):
    return round(X0 + S * x), round(Y0 - S * y)


def arrow(v, color, width, dash):
    x1, y1 = px(*v)
    L = (v[0] ** 2 + v[1] ** 2) ** 0.5
    ux, uy = v[0] / L, -v[1] / L            # unit direction in pixel space
    bx, by = x1 - 11 * ux, y1 - 11 * uy     # base of the head
    hx, hy = -uy * 5, ux * 5
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{X0}" y1="{Y0}" x2="{round(bx)}" y2="{round(by)}" stroke="{color}" '
            f'stroke-width="{width}"{d}/>'
            f'<polygon points="{x1},{y1} {round(bx + hx)},{round(by + hy)} '
            f'{round(bx - hx)},{round(by - hy)}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# grid and axes
g = []
for i in range(-1, 7):
    g.append(f'M{px(i, YMIN)[0]} {px(0, YMIN)[1]}V{px(0, YMAX)[1]}')
for j in range(-4, 6):
    g.append(f'M{px(XMIN, 0)[0]} {px(0, j)[1]}H{px(XMAX, 0)[0]}')
out.append(f'<path d="{"".join(g)}" stroke="#ddd8d0" stroke-width="1"/>')
out.append(f'<path d="M{px(XMIN, 0)[0]} {Y0}H{px(XMAX, 0)[0]}M{X0} {px(0, YMIN)[1]}V{px(0, YMAX)[1]}" '
           f'stroke="{INK}" stroke-width="1"/>')
# eigenlines y = x and y = -2x, clipped to the box: end points, label, label position
for (p1, p2), lab, pos in ((((-1.5, -1.5), (5.6, 5.6)), "λ = 5", (5.15, 4.3)),
                           (((-1.5, 3), (2.25, -4.5)), "λ = 2", (-1.45, 3.4))):
    x1, y1 = px(*p1)
    x2, y2 = px(*p2)
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#8a8580" '
               f'stroke-width="1.5" stroke-dasharray="9 4 2 4"/>')
    tx, ty = px(*pos)
    out.append(f'<text x="{tx}" y="{ty}" fill="#5a5550">{lab}</text>')
for v, lv, lav, ov, oav in VECS:
    av = apply(v)
    out.append(arrow(av, RED, 2, "6 3"))
    out.append(arrow(v, BLUE, 2.5, ""))
    x, y = px(*v)
    out.append(f'<text x="{x + ov[0]}" y="{y + ov[1]}" fill="{BLUE}" font-style="italic">{lv}</text>')
    x, y = px(*av)
    out.append(f'<text x="{x + oav[0]}" y="{y + oav[1]}" fill="{RED}" font-style="italic">{lav}</text>')
# tick labels
for i in (2, 4, 6):
    x, y = px(i, 0)
    out.append(f'<text x="{x}" y="{y + 16}" text-anchor="middle" font-size="11">{i}</text>')
for j in (-4, -2, 2, 4):
    x, y = px(0, j)
    out.append(f'<text x="{x - 6}" y="{y + 4}" text-anchor="end" font-size="11">'
               f'{str(j).replace("-", "−")}</text>')
# legend
out.append(f'<line x1="200" y1="{H - 38}" x2="236" y2="{H - 38}" stroke="{BLUE}" stroke-width="2.5"/>'
           f'<text x="244" y="{H - 34}">vector v</text>'
           f'<line x1="200" y1="{H - 16}" x2="236" y2="{H - 16}" stroke="{RED}" stroke-width="2" '
           f'stroke-dasharray="6 3"/><text x="244" y="{H - 12}">its image Av</text>'
           f'<line x1="200" y1="{H - 60}" x2="236" y2="{H - 60}" stroke="#8a8580" stroke-width="1.5" '
           f'stroke-dasharray="9 4 2 4"/><text x="244" y="{H - 56}">eigenline</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
