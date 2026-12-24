"""Velocity field of a sliding ladder, described in two equivalent ways.

Ladder of length 3 m at 60 degrees to the floor; its foot A slides away from the wall at 0.5 m/s.
Left: every point has the velocity of A (dashed) plus a rotation about A (dotted); the sum is solid.
Right: the same solid velocities as a pure rotation about the instantaneous centre C.
Used by content/mechanics/rigid-body/rigid-body-kinematics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/ladder-instantaneous-centre.py
"""
from math import hypot, pi, sin, cos
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330


def it(s, sub=""):
    """Italic symbol with an optional upright subscript."""
    tail = f'<tspan dy="4" font-size="11">{sub}</tspan><tspan dy="-4">&#8203;</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{tail}'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(x1, y1, x2, y2, color=INK, w=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}" '
            f'stroke-width="{w}" fill="none"{d}/>')


def arrow(x1, y1, x2, y2, color=INK, w=2, dash=""):
    """Arrow from (x1, y1) to (x2, y2), in pixels."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    head = f"{x2:.1f},{y2:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} {bx + 4 * uy:.1f},{by - 4 * ux:.1f}"
    return line(x1, y1, bx, by, color, w, dash) + f'<polygon points="{head}" fill="{color}"/>'


def dot(x, y, color=INK, r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

L, TH, VA = 3.0, pi / 3, 0.5
A, B, C = (L * cos(TH), 0), (0, L * sin(TH)), (L * cos(TH), L * sin(TH))
OMEGA = VA / C[1]                     # rad/s, anticlockwise
S, VS = 82, 125                       # pixels per metre, pixels per (m/s)


def rot(p, c):
    """Velocity of p in a rotation at OMEGA about c."""
    return -OMEGA * (p[1] - c[1]), OMEGA * (p[0] - c[0])


for x0, right in ((70, False), (425, True)):
    def px(p):
        return x0 + S * p[0], 285 - S * p[1]

    def varrow(p, v, color, w=2, dash=""):
        x, y = px(p)
        return arrow(x, y, x + VS * v[0], y - VS * v[1], color, w, dash)

    out.append(line(x0, 45, x0, 285) + line(x0, 285, x0 + 215, 285))
    out.append(line(*px(A), *px(B), "#d3c6b0", 8))
    if right:
        for k in (0, 0.25, 0.5, 0.75, 1):
            p = (A[0] * (1 - k), B[1] * k)
            out.append(line(*px(C), *px(p), GREEN, 1.2, "4 3"))
    for k in (0, 0.25, 0.5, 0.75, 1):
        p = (A[0] * (1 - k), B[1] * k)
        v = rot(p, C)
        if not right and k > 0:
            out.append(varrow(p, (VA, 0), BLUE, 1.6, "6 3"))
            q = (p[0] + VA * VS / S, p[1])
            out.append(varrow(q, rot(p, A), OCHRE, 1.8, "2 3"))
        out.append(varrow(p, v, RED, 2.4))
        out.append(dot(*px(p), INK, 3.5))
    ax, ay = px(A)
    bx, by = px(B)
    out.append(text(ax, ay + 20, "A"))
    out.append(text(bx - 14, by + 4, "B"))
    if right:
        cx, cy = px(C)
        out.append(dot(cx, cy, GREEN, 5) + text(cx + 14, cy + 5, "C", GREEN))
        out.append(text(cx + 10, cy + 100, "2.60 m", GREEN, "start"))
        out.append(text((bx + cx) / 2, cy - 8, "1.50 m", GREEN))
        out.append(text(ax + 10, ay - 12, f'{it("v", "A")} = 0.50 m/s', RED, "start"))
        out.append(text(bx - 7, by + 50, "0.29 m/s", RED, "end"))
out.append(text(170, 20, "translation with A + rotation about A"))
out.append(text(520, 20, "rotation about C alone"))
for i, (c, d, s) in enumerate(((BLUE, "6 3", f'{it("v", "A")}, the same for all'), (OCHRE, "2 3", "rotation about A"), (RED, "", "sum: actual velocity"))):
    out.append(line(222, 60 + 20 * i, 248, 60 + 20 * i, c, 2.2, d) + text(254, 64 + 20 * i, s, INK, "start"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
