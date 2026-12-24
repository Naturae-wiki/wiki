"""An oblique plane lattice and its reciprocal lattice, drawn with the same axes.

Left: direct lattice with primitive vectors a1, a2 and the family of lattice lines (11), spacing d.
Right: reciprocal lattice, b_i . a_j = 2 pi delta_ij, with b1, b2, the vector G = b1 + b2, which is
perpendicular to the lines on the left and has length 2 pi / d, and the first Brillouin zone,
found by cutting a large square with the bisectors of the shortest vectors.
Used by content/condensed-matter-physics/crystal-structure/reciprocal-lattice.md.

Run: python figures/condensed-matter-physics/crystal-structure/direct-and-reciprocal-lattice.py
"""
from math import hypot, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 680, 330, 306, 34
S = 62                       # pixels per unit length on the left
A1, A2 = (1.25, 0.0), (0.4, 1.0)
DET = A1[0] * A2[1] - A1[1] * A2[0]
B1 = (2 * pi * A2[1] / DET, -2 * pi * A2[0] / DET)
B2 = (-2 * pi * A1[1] / DET, 2 * pi * A1[0] / DET)
T = 62 / (2 * pi)            # pixels per unit wave vector on the right
C1, C2 = (170, 190), (510, 185)
G = (B1[0] + B2[0], B1[1] + B2[1])
D = 2 * pi / hypot(*G)


def left(x, y):
    return C1[0] + S * x, C1[1] - S * y


def right(x, y):
    return C2[0] + T * x, C2[1] - T * y


def cut(poly, g):
    """Keep the part of a convex polygon with r . g <= g^2 / 2."""
    def f(p):
        return p[0] * g[0] + p[1] * g[1] - (g[0] ** 2 + g[1] ** 2) / 2
    res = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        fp, fq = f(p), f(q)
        if fp <= 0:
            res.append(p)
        if fp * fq < 0:
            s = fp / (fp - fq)
            res.append((p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])))
    return res


def arrow(p, q, color, width=2, dash=""):
    (x, y), (u, v) = p, q
    n = hypot(u - x, v - y)
    ex, ey = (u - x) / n, (v - y) / n
    bx, by = u - 10 * ex, v - 10 * ey
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x:.1f} {y:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<polygon points="{u:.1f},{v:.1f} {bx - 4 * ey:.1f},{by + 4 * ex:.1f} '
            f'{bx + 4 * ey:.1f},{by - 4 * ex:.1f}" fill="{color}"/>')


def label(x, y, s, color=INK):
    w = 7.2 * len(s.replace("<tspan font-weight=\"bold\">", "").replace("</tspan>", "")) + 4
    return (f'<rect x="{x - 2:.1f}" y="{y - 11:.1f}" width="{w:.0f}" height="15" fill="#fff"/>'
            f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}">{s}</text>')


def bold(s):
    return f'<tspan font-weight="bold">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       '<text x="170" y="18" text-anchor="middle">direct lattice (lengths)</text>',
       '<text x="510" y="18" text-anchor="middle">reciprocal lattice (inverse lengths)</text>']
# lattice lines G . r = 2 pi m, clipped to the left panel
u = (-G[1] / hypot(*G), G[0] / hypot(*G))
nrm = (G[0] / hypot(*G), G[1] / hypot(*G))
seg = ""
for m in range(-6, 7):
    pts = []
    for i in range(-500, 501):
        x, y = left(m * D * nrm[0] + i / 100 * u[0], m * D * nrm[1] + i / 100 * u[1])
        if 16 <= x <= 326 and Y1 <= y <= Y0:
            pts.append((x, y))
    if len(pts) > 40:
        seg += f"M{pts[0][0]:.1f} {pts[0][1]:.1f}L{pts[-1][0]:.1f} {pts[-1][1]:.1f}"
out.append(f'<path d="{seg}" stroke="{GREEN}" stroke-dasharray="6 4" fill="none"/>')
big = 1e3
zone = [(-big, -big), (big, -big), (big, big), (-big, big)]
for i in range(-2, 3):
    for j in range(-2, 3):
        if i or j:
            zone = cut(zone, (i * B1[0] + j * B2[0], i * B1[1] + j * B2[1]))
zone = [right(*p) for p in zone]
out.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in zone)}" fill="{BLUE}" '
           f'fill-opacity="0.15" stroke="{BLUE}" stroke-dasharray="3 3"/>')
for f, v1, v2, x0, x1 in ((left, A1, A2, 16, 326), (right, B1, B2, 360, 664)):
    dots = ""
    for i in range(-7, 8):
        for j in range(-7, 8):
            x, y = f(i * v1[0] + j * v2[0], i * v1[1] + j * v2[1])
            if x0 <= x <= x1 and Y1 <= y <= Y0:
                dots += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5"/>'
    out.append(dots)
out += [arrow(left(0, 0), left(*A1), INK), arrow(left(0, 0), left(*A2), INK),
        arrow(right(0, 0), right(*B1), INK), arrow(right(0, 0), right(*B2), INK),
        arrow(right(0, 0), right(*G), GREEN, 2, "6 4")]
# spacing d between two neighbouring lines
p, q = left(-1.35 * nrm[0] - 1.0 * u[0] * 0 - 0, -1.35 * nrm[1]), None
k0 = -2 * D
s0 = -0.75
p = left(k0 * nrm[0] + s0 * u[0], k0 * nrm[1] + s0 * u[1])
q = left((k0 + D) * nrm[0] + s0 * u[0], (k0 + D) * nrm[1] + s0 * u[1])
out.append(f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}" stroke="{RED}" stroke-width="3"/>')
out.append(label(q[0] + 4, q[1] + 14, "d", RED))
x, y = left(*A1)
out.append(label(x - 34, y + 18, bold("a") + "₁"))
x, y = left(*A2)
out.append(label(x - 32, y + 8, bold("a") + "₂"))
x, y = right(*B1)
out.append(label(x + 8, y + 5, bold("b") + "₁"))
x, y = right(*B2)
out.append(label(x - 26, y + 5, bold("b") + "₂"))
x, y = right(*G)
out.append(label(x + 8, y - 6, bold("G") + " = " + bold("b") + "₁ + " + bold("b") + "₂", GREEN))
out.append(f'<text x="{C2[0]}" y="{C2[1] + 24}" text-anchor="middle" fill="{BLUE}" font-size="11">zone</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
