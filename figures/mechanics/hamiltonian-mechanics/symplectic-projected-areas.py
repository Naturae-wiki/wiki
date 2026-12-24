"""A canonical map with two degrees of freedom trades area between the (q1, p1) and (q2, p2) planes.

Two vectors X and Y span a parallelogram in the four-dimensional phase space. Left: its
signed areas on the two planes before the map; after the coupled kick P1 = p1 + c q2, P2 = p2 + c q1,
followed by the free motion Q = q + P, each area has changed but the sum omega(X, Y) has not.
Used by content/mechanics/hamiltonian-mechanics/symplectic-structure.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(points, color=INK, width=1.5, dash="", fill="none", close=False, opacity=1):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")
    extra = (f' stroke-dasharray="{dash}"' if dash else "") + (
        f' fill-opacity="{opacity}"' if opacity != 1 else "")
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.5, dash=""):
    """Straight arrow in pixels, head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    line([(x0, y0), (x1 - 7 * ux, y1 - 7 * uy)], color, width, dash)
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}Z" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


C = 0.5
X = (1.0, 0.0, 0.0, 0.5)        # (q1, p1, q2, p2)
Y = (0.0, 1.0, -1.0, 0.0)


def step(z):
    q1, p1, q2, p2 = z
    p1, p2 = p1 + C * q2, p2 + C * q1
    return q1 + p1, p1, q2 + p2, p2


def area(a, b, i):
    """dq_i ^ dp_i of two vectors."""
    return a[2 * i] * b[2 * i + 1] - a[2 * i + 1] * b[2 * i]


U = 58
PANELS = ((82, 0, 0), (234, 0, 1), (416, 1, 0), (578, 1, 1))
CY = 162
for cx, after, i in PANELS:
    a, b = (step(X), step(Y)) if after else (X, Y)
    color = RED if i else BLUE
    s = area(a, b, i)
    ox = {(0, 0): -28, (0, 1): 26, (1, 0): -42, (1, 1): -6}[after, i]
    o = (cx + ox, CY + (22 if (after, i) != (1, 1) else 10))

    def pix(z, i=i, o=o):
        return o[0] + U * z[2 * i], o[1] - U * z[2 * i + 1]

    arrow(cx - 68, o[1], cx + 72, o[1], width=1)
    arrow(o[0], CY + 74, o[0], CY - 78, width=1)
    text(cx + 72, o[1] + 16, f'{it("q")}{"₂" if i else "₁"}', anchor="end")
    text(o[0] - 6, CY - 70, f'{it("p")}{"₂" if i else "₁"}', anchor="end")
    total = tuple(u + v for u, v in zip(a, b))
    line([o, pix(a), pix(total), pix(b)], color, 1, "3 3", color, True, 0.2)
    for vec, name, width in ((a, "X", 2.6), (b, "Y", 1.6)):
        tip = pix(vec)
        arrow(*o, *tip, color, width)
        dx = 7 if tip[0] >= o[0] else -7
        dy = 17 if after and i == 0 and name == "X" else -6
        text(tip[0] + dx - (12 if dy > 0 else 0), tip[1] + dy, name, color, "start" if dx > 0 else "end", ' font-weight="bold"')
    text(cx, 258, f"area {s:.2f}", color, "middle", ' font-weight="bold"')
    print("after" if after else "before", i + 1, a, b, s)
for cx, after, name in ((158, 0, "before the map"), (497, 1, "after the map")):
    a, b = (step(X), step(Y)) if after else (X, Y)
    text(cx, 20, name, anchor="middle", extra=' font-weight="bold"')
    text(cx, 258, "+", anchor="middle")
    text(cx, 284, f"sum {area(a, b, 0) + area(a, b, 1):.2f}", anchor="middle", extra=' font-weight="bold"')
arrow(312, 16, 342, 16, INK, 2)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
