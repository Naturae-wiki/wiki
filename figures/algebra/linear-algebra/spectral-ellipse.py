"""What the spectral theorem says about the symmetric matrix A = [[2, 1], [1, 2]].

The unit circle (dashed) is mapped by A onto an ellipse (solid). Its axes lie along the orthonormal
eigenvectors (1, 1)/sqrt2 and (1, -1)/sqrt2, at right angles, and the semi-axes are the
eigenvalues 3 and 1. A generic unit vector, (1, 0), is sent to (2, 1), off its own line.
Used by content/algebra/linear-algebra/spectral-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/linear-algebra/spectral-ellipse.py
"""
from math import cos, sin, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
A = ((2, 1), (1, 2))
W, H = 450, 400
S, X0, Y0 = 52, 200, 200


def apply(v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


def px(x, y):
    return round(X0 + S * x), round(Y0 - S * y)


def arrow(v, colour, width=2.5, dash=""):
    x1, y1 = px(*v)
    L = sqrt(v[0] ** 2 + v[1] ** 2)
    ux, uy = v[0] / L, -v[1] / L
    bx, by = x1 - 11 * ux, y1 - 11 * uy
    hx, hy = -uy * 5, ux * 5
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{X0}" y1="{Y0}" x2="{round(bx)}" y2="{round(by)}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/><polygon points="{x1},{y1} {round(bx + hx)},{round(by + hy)} '
            f'{round(bx - hx)},{round(by - hy)}" fill="{colour}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
out.append(f'<path d="M10 {Y0}H{W - 10}M{X0} {H - 10}V10" stroke="#bdb7ae"/>')
circle = [(cos(2 * pi * k / 120), sin(2 * pi * k / 120)) for k in range(120)]
pts = " ".join("{},{}".format(*px(*p)) for p in circle)
out.append(f'<polygon points="{pts}" fill="none" stroke="#8a8580" stroke-width="1.5" '
           f'stroke-dasharray="5 3"/>')
pts = " ".join("{},{}".format(*px(*apply(p))) for p in circle)
out.append(f'<polygon points="{pts}" fill="{BLUE}" fill-opacity="0.08" stroke="{BLUE}" '
           f'stroke-width="2"/>')
# principal axes, dash-dot, through the origin
r = 3.6 / sqrt(2)
for sx in (1, -1):
    x1, y1 = px(-r, -sx * r)
    x2, y2 = px(r, sx * r)
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#8a8580" '
               f'stroke-dasharray="9 4 2 4"/>')
c = 1 / sqrt(2)
out.append(arrow((3 * c, 3 * c), RED, 2, "6 3"))     # A e1 = 3 e1
out.append(arrow((c, c), RED, 3))                    # e1
out.append(arrow((c, -c), GREEN, 3))                 # e2, A e2 = e2
out.append(arrow(apply((1, 0)), INK, 1.5, "2 3"))    # A (1, 0)
out.append(arrow((1, 0), INK, 1.5))                  # (1, 0)
lab = [((3 * c, 3 * c), (-8, -10), RED, "end", "Au₁ = 3u₁"),
       ((c, c), (-6, -6), RED, "end", "u₁"),
       ((c, -c), (8, 12), GREEN, "start", "u₂ = Au₂ (λ = 1)"),
       ((2, 1), (8, 4), INK, "start", "A(1, 0) = (2, 1)"),
       ((1, 0), (4, 16), INK, "start", "(1, 0)")]
for p, (dx, dy), colour, anchor, text in lab:
    x, y = px(*p)
    fill = "#3f6327" if colour == GREEN else colour
    out.append(f'<text x="{x + dx}" y="{y + dy}" fill="{fill}" text-anchor="{anchor}" '
               f'font-style="italic">{text}</text>')
out.append(f'<text x="12" y="22">semi-axes: 3 along u₁, 1 along u₂</text>')
out.append(f'<text x="12" y="{H - 30}" fill="#5a5550">dashed circle: unit vectors</text>')
out.append(f'<text x="12" y="{H - 12}" fill="{BLUE}">solid ellipse: their images under A</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
