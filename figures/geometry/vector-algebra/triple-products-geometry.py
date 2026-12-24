"""Triple products, drawn for B = (2, 0, 0), C = (0.8, 1.6, 0), A = (0.6, 0.5, 1.4).

(a) Scalar triple product: the parallelepiped with edges A, B, C. The base spanned by B and C
    has area |B x C| = 3.2 and unit normal n; the height is A . n = 1.4, so the volume is
    A . (B x C) = 4.48.
(b) Vector triple product: B x C = (0, 0, 3.2) is normal to the plane of B and C, and
    A x (B x C) = B (A . C) - C (A . B) = (1.6, -1.92, 0) lies back in that plane.
Used by content/geometry/vector-algebra/triple-products.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-algebra/triple-products-geometry.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
A, B, C = (0.6, 0.5, 1.4), (2.0, 0.0, 0.0), (0.8, 1.6, 0.0)


def add(*vs):
    return tuple(sum(c) for c in zip(*vs))


def scale(k, v):
    return tuple(k * c for c in v)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


BxC = cross(B, C)
AxBxC = cross(A, BxC)
assert all(abs(p - q) < 1e-12 for p, q in zip(AxBxC, add(scale(dot(A, C), B), scale(-dot(A, B), C))))
VOL = dot(A, BxC)

W, H = 720, 325
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=13, anchor="middle", style=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{style}>{s}</text>')


def projector(ox, oy, k=62, lean=0.55, rise=0.32):
    """Axonometric view: x to the right, y receding upwards (to the right if lean > 0), z up."""
    return lambda p: (ox + k * (p[0] + lean * p[1]), oy - k * (p[2] + rise * p[1]))


def poly(P, pts, fill, stroke="none", dash=None, opacity=1):
    d = " ".join(f"{x:.0f},{y:.0f}" for x, y in map(P, pts))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polygon points="{d}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}"{da}/>')


def seg(P, p, q, colour=INK, width=1, dash=None):
    (x1, y1), (x2, y2) = P(p), P(q)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{colour}" '
               f'stroke-width="{width}"{da}/>')


def arrow(P, p, q, colour, width=2.5, dash=None):
    (x1, y1), (x2, y2) = P(p), P(q)
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    bx, by = x2 - 11 * ux, y2 - 11 * uy
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{bx:.0f}" y2="{by:.0f}" stroke="{colour}" '
               f'stroke-width="{width}"{da}/>')
    out.append(f'<polygon points="{x2:.0f},{y2:.0f} {bx - 4.5 * uy:.0f},{by + 4.5 * ux:.0f} '
               f'{bx + 4.5 * uy:.0f},{by - 4.5 * ux:.0f}" fill="{colour}"/>')


O = (0, 0, 0)
# (a) parallelepiped
P = projector(55, 225)
text(185, 24, "(a) A \u00b7 (B \u00d7 C) = volume")
poly(P, [O, B, add(B, C), C], BLUE, opacity=0.15)                       # base
for e in (B, C):                                                         # side walls, light
    poly(P, [O, e, add(e, A), A], OCHRE, opacity=0.06)
top = [A, add(A, B), add(A, B, C), add(A, C)]
poly(P, top, "none", stroke=INK)
for v in (B, C, add(B, C)):                                              # vertical-ish edges
    seg(P, v, add(v, A), INK, 1, None if v != C else "4 3")
seg(P, B, add(B, C), INK, 1)
seg(P, C, add(B, C), INK, 1, "4 3")
arrow(P, O, B, BLUE)
arrow(P, O, C, BLUE)
arrow(P, O, A, RED)
foot = (A[0], A[1], 0)                                                   # height A . n
seg(P, foot, A, GREEN, 1.8, "5 3")
mid = add(scale(0.5, add(B, C)), (0.45, 0.2, 0))                         # a point on the base
arrow(P, mid, add(mid, (0, 0, 1)), GREEN, 2)                             # unit normal n
x, y = P(B); text(x + 2, y + 20, "B", BLUE, 14)
x, y = P(C); text(x + 2, y + 20, "C", BLUE, 14, "start")
x, y = P(A); text(x - 8, y + 4, "A", RED, 14, "end")
x, y = P(add(mid, (0, 0, 1))); text(x + 6, y + 4, "n", GREEN, 14, "start")
x, y = P((A[0], A[1], 0.9)); text(x + 6, y, "h", GREEN, 14, "start")
text(185, 296, f"base area |B \u00d7 C| = {math.hypot(*BxC):.1f}, unit normal n,", INK, 12)
text(185, 313, f"height h = A \u00b7 n = {A[2]:.1f}, volume = {VOL:.2f}", INK, 12)

# (b) vector triple product
P = projector(470, 190, 62, -0.3, 0.5)
text(560, 24, "(b) A \u00d7 (B \u00d7 C) lies in the plane of B and C")
plane = [(-0.6, -2.2, 0), (2.4, -2.2, 0), (2.4, 2.0, 0), (-0.6, 2.0, 0)]
poly(P, plane, BLUE, opacity=0.10)
poly(P, plane, "none", stroke=BLUE, dash="2 3")
arrow(P, O, scale(1 / 3.2 * 1.6, BxC), GREEN, 2.5)                        # drawn at half length
arrow(P, O, B, BLUE)
arrow(P, O, C, BLUE)
arrow(P, O, A, RED)
arrow(P, O, AxBxC, OCHRE, 2.5, "6 3")
x, y = P(B); text(x + 2, y + 20, "B", BLUE, 14)
x, y = P(C); text(x + 8, y + 2, "C", BLUE, 14, "start")
x, y = P(A); text(x + 8, y + 2, "A", RED, 14, "start")
x, y = P(scale(0.5, BxC)); text(x - 8, y + 6, "B \u00d7 C", GREEN, 13, "end")
x, y = P(AxBxC); text(x - 30, y + 20, "A \u00d7 (B \u00d7 C)", OCHRE, 13, "middle")
text(560, 296, "A \u00d7 (B \u00d7 C) = B (A \u00b7 C) \u2212 C (A \u00b7 B)", INK, 12)
text(560, 313, "(B \u00d7 C drawn at half its length)", INK, 12)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")

if __name__ == "__main__":
    print("BxC", BxC, "AxBxC", AxBxC, "volume", VOL)
