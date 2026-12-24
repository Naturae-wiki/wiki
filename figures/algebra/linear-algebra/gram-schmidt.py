"""The Gram-Schmidt procedure in the real plane, with the standard inner product (dot product).

Start from the basis v1 = (3, 1), v2 = (2, 2). Normalize v1 to get e1; subtract from v2 its
projection on e1, which leaves a vector w2 orthogonal to e1; normalize w2 to get e2. The
projection length is the inner product of e1 and v2.
Used by content/algebra/linear-algebra/inner-product.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/linear-algebra/gram-schmidt.py
"""
from math import atan2, cos, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
GREY = "#9a948e"
W, H = 600, 300
S = 70                    # pixels per unit
OX, OY = 70, 250          # pixel position of the origin

V1, V2 = (3.0, 1.0), (2.0, 2.0)


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def norm(u):
    return sqrt(dot(u, u))


def scale(k, u):
    return (k * u[0], k * u[1])


def sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


E1 = scale(1 / norm(V1), V1)
C = dot(E1, V2)                 # projection length, the inner product of e1 and v2
PROJ = scale(C, E1)
W2 = sub(V2, PROJ)
E2 = scale(1 / norm(W2), W2)
assert abs(dot(E1, E2)) < 1e-12 and abs(norm(E2) - 1) < 1e-12


def P(p):
    return round(OX + S * p[0]), round(OY - S * p[1])


def arrow(p, q, color, width=2.5, dash=""):
    ang = atan2(q[1] - p[1], q[0] - p[0])
    L, hw = 11, 4.5
    bx, by = q[0] - L * cos(ang), q[1] - L * sin(ang)
    h1 = (round(bx + hw * sin(ang)), round(by - hw * cos(ang)))
    h2 = (round(bx - hw * sin(ang)), round(by + hw * cos(ang)))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{p[0]} {p[1]}L{round(bx)} {round(by)}" stroke="{color}" '
            f'stroke-width="{width}"{d}/>'
            f'<polygon points="{q[0]},{q[1]} {h1[0]},{h1[1]} {h2[0]},{h2[1]}" fill="{color}"/>')


def text(x, y, s, color=INK, anchor="start", size=12, italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}"{st}>{s}</text>')


def num(x, d):
    """Number with d decimals and a true minus sign."""
    return f"{x:.{d}f}".replace("-", "−")


def sym(name, i):
    """Italic vector name with a subscript digit, e.g. v₁."""
    return f'<tspan font-style="italic">{name}</tspan>{"₀₁₂"[i]}'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']

o = P((0, 0))
out.append(f'<path d="M{o[0] - 20} {o[1]}H{P((3.5, 0))[0]}M{o[0]} {o[1] + 20}V{P((0, 3.1))[1]}" '
           f'stroke="{GREY}" stroke-width="1"/>')
# unit circle arc, where e1 and e2 end
arc_a, arc_b = P((1, 0)), P((0, 1))
out.append(f'<path d="M{arc_a[0]} {arc_a[1]}A{S} {S} 0 0 0 {arc_b[0]} {arc_b[1]}" fill="none" '
           f'stroke="{GREY}" stroke-dasharray="2 3"/>')
# line of v1, extended
far = P(scale(3.4 / V1[0], V1))
out.append(f'<path d="M{o[0]} {o[1]}L{far[0]} {far[1]}" stroke="{GREY}" stroke-width="1" '
           f'stroke-dasharray="1 4"/>')

pp, pv2 = P(PROJ), P(V2)
# right-angle mark at the foot of the projection
k = 10 / S
c1 = P((PROJ[0] - k * E1[0], PROJ[1] - k * E1[1]))
c2 = P((PROJ[0] - k * E1[0] + k * E2[0], PROJ[1] - k * E1[1] + k * E2[1]))
c3 = P((PROJ[0] + k * E2[0], PROJ[1] + k * E2[1]))
out.append(f'<path d="M{c1[0]} {c1[1]}L{c2[0]} {c2[1]}L{c3[0]} {c3[1]}" fill="none" '
           f'stroke="{INK}" stroke-width="1"/>')

out.append(arrow(o, P(V1), BLUE, 2))
out.append(arrow(o, pv2, RED, 2))
out.append(arrow(o, pp, GREEN, 3, "7 4"))
out.append(arrow(pp, pv2, OCHRE, 2.5, "3 3"))
out.append(arrow(o, P(E1), INK, 3))
out.append(arrow(o, P(E2), INK, 3))

q = P(V1)
out.append(text(q[0] + 6, q[1] + 4, f'{sym("v", 1)} = (3, 1)', BLUE))
out.append(text(pv2[0] + 6, pv2[1] - 4, f'{sym("v", 2)} = (2, 2)', RED))
q = P((PROJ[0] * 0.72, PROJ[1] * 0.72))
out.append(text(q[0] + 4, q[1] + 20, f"projection {C:.2f} {sym('e', 1)}", GREEN))
mid = P((PROJ[0] + W2[0] / 2, PROJ[1] + W2[1] / 2))
out.append(text(mid[0] + 8, mid[1] + 4, f'{sym("w", 2)}', OCHRE))
q = P(E1)
out.append(text(q[0] + 2, q[1] + 22, sym("e", 1), INK, "middle"))
q = P(E2)
out.append(text(q[0] - 8, q[1] - 2, sym("e", 2), INK, "end"))
out.append(text(o[0] - 6, o[1] + 16, "0", INK, "end", italic=True))

# --- Steps, with the computed numbers ---
x0, y0 = 345, 40
steps = [
    ("1.", f"{sym('e', 1)} = {sym('v', 1)} / |{sym('v', 1)}| = ({num(E1[0], 3)}, {num(E1[1], 3)})"),
    ("2.", f"projection length {sym('e', 1)} · {sym('v', 2)} = {C:.3f}"),
    ("3.", f"{sym('w', 2)} = {sym('v', 2)} − {C:.3f} {sym('e', 1)} = ({num(W2[0], 1)}, {num(W2[1], 1)})"),
    ("4.", f"{sym('e', 2)} = {sym('w', 2)} / |{sym('w', 2)}| = ({num(E2[0], 3)}, {num(E2[1], 3)})"),
]
out.append(text(x0, y0 - 14, "Gram–Schmidt, standard inner product", INK, size=13))
for i, (n, s) in enumerate(steps):
    out.append(text(x0, y0 + 10 + 22 * i, n, INK, size=12))
    out.append(text(x0 + 20, y0 + 10 + 22 * i, s, INK, size=12))
out.append(text(x0, y0 + 108, f"check: {sym('e', 1)} · {sym('e', 2)} = {abs(dot(E1, E2)):.0f},  "
                f"|{sym('e', 2)}| = {norm(E2):.0f}", INK, size=12))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
