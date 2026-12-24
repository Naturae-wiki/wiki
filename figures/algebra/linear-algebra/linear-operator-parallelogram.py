"""Action of the linear operator A = [[2, 1], [1, 2]] on the plane.

The unit square (dashed) is mapped to a parallelogram whose sides are the columns of A, the
images of the basis vectors e1 and e2. Its area is det A = 3. The diagonal direction (1, 1) is
stretched by 3 and the anti-diagonal direction (1, -1) is left unchanged.
Used by content/algebra/linear-algebra/linear-operators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/linear-algebra/linear-operator-parallelogram.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
A = ((2, 1), (1, 2))
W, H = 520, 400
OX, OY, SC = 190, 300, 70   # pixel position of the origin and pixels per unit


def apply(v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


def P(v):
    """Plane coordinates -> integer pixel coordinates."""
    return round(OX + SC * v[0]), round(OY - SC * v[1])


def arrow(v, color, width=2, w0=(0, 0)):
    (x0, y0), (x1, y1) = P(w0), P(v)
    dx, dy = x1 - x0, y1 - y0
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    a = (round(x1 - 11 * ux + 5 * uy), round(y1 - 11 * uy - 5 * ux))
    b = (round(x1 - 11 * ux - 5 * uy), round(y1 - 11 * uy + 5 * ux))
    return (f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{color}" stroke-width="{width}"/>'
            f'<polygon points="{x1},{y1} {a[0]},{a[1]} {b[0]},{b[1]}" fill="{color}"/>')


det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
e1, e2 = apply((1, 0)), apply((0, 1))
corner = apply((1, 1))
d_img, a_img = apply((1, 1)), apply((1, -1))
assert d_img == (3, 3) and a_img == (1, -1) and det == 3

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# light grid and axes
g = []
for k in range(-2, 5):
    x, _ = P((k, 0)); _, y = P((0, k))
    if -1 <= k <= 4:
        g.append(f"M{x} {P((0, -1))[1]}V{P((0, 3.6))[1]}")
    if -1 <= k <= 3:
        g.append(f"M{P((-2, 0))[0]} {y}H{P((4.4, 0))[0]}")
out.append(f'<path d="{"".join(g)}" stroke="#d8d2c8" fill="none"/>')
xa, ya = P((-2, 0)), P((4.4, 0))
out.append(f'<path d="M{xa[0]} {xa[1]}H{ya[0]}M{P((0, -1))[0]} {P((0, -1))[1]}V{P((0, 3.6))[1]}" '
           f'stroke="{INK}" fill="none"/>')
# eigen-directions (dashed)
for (p, q), col in ((((-0.6, -0.6), (3.5, 3.5)), GREEN), (((-1.9, 1.9), (1.25, -1.25)), OCHRE)):
    (x0, y0), (x1, y1) = P(p), P(q)
    out.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{col}" '
               f'stroke-dasharray="7 5" stroke-width="1.5"/>')
# parallelogram and unit square
pts = " ".join(f"{P(v)[0]},{P(v)[1]}" for v in ((0, 0), e1, corner, e2))
out.append(f'<polygon points="{pts}" fill="{BLUE}" fill-opacity="0.15" stroke="{BLUE}" stroke-width="2"/>')
sq = " ".join(f"{P(v)[0]},{P(v)[1]}" for v in ((0, 0), (1, 0), (1, 1), (0, 1)))
out.append(f'<polygon points="{sq}" fill="none" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 3"/>')
# basis vectors and images
out.append(arrow((1, 0), INK)); out.append(arrow((0, 1), INK))
out.append(arrow(e1, RED, 2.5)); out.append(arrow(e2, RED, 2.5))
# labels
def T(v, s, dx=0, dy=0, col=INK, anchor="start"):
    x, y = P(v)
    return f'<text x="{x + dx}" y="{y + dy}" fill="{col}" text-anchor="{anchor}">{s}</text>'
it = lambda s: f'<tspan font-style="italic">{s}</tspan>'
out.append(T((1, 0), f'{it("e")}₁', 4, 18))
out.append(T((0, 1), f'{it("e")}₂', -24, 4))
out.append(T(e1, f'{it("A")}{it("e")}₁ = (2, 1)', 8, 14, RED))
out.append(T(e2, f'{it("A")}{it("e")}₂ = (1, 2)', -112, -6, RED))
out.append(T(corner, "(3, 3)", 8, 4))
out.append(T((1.55, 1.45), f"area = det {it('A')} = {det}", -50, 0, BLUE))
out.append(T((3.5, 3.5), "stretched × 3", -6, -8, GREEN, "end"))
out.append(T((1.25, -1.25), "(1, −1): unchanged", 8, -2, OCHRE))
out.append(T((2.1, -0.75), "unit square: dashed", 0, -14, INK))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
