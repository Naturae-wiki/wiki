"""Parallel transport around a sphere octant and around a flat triangle.

Used by content/geometry/differential-geometry/curvature.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/differential-geometry/parallel-transport-octant.py
"""
from math import atan2, cos, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
out = []


def line(points, color=INK, width=1.5, dash="", fill="none", close=False, alpha=1):
    """Polyline through pixel points."""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("z" if close else "")
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    extra += f' fill-opacity="{alpha}"' if alpha < 1 else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{extra}/>')


def arrow(p, q, color=INK, width=1.8, head=8, dash=""):
    """Straight arrow from pixel point p to q."""
    a = atan2(q[1] - p[1], q[0] - p[0])
    bx, by = q[0] - head * cos(a), q[1] - head * sin(a)
    sx, sy = 0.42 * head * sin(a), 0.42 * head * cos(a)
    line([p, (bx, by)], color, width, dash)
    line([q, (bx + sx, by - sy), (bx - sx, by + sy)], color, 0.5, fill=color, close=True)


def dot(p, color=INK, r=4.5, fill=None):
    out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>')


def text(x, y, s, color=INK, anchor="middle", size=13):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
               f'fill="{color}">{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def write(w, h):
    top = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([top, *out, "</svg>"]) + "\n", encoding="utf-8")


R, OX, OY = 122, 165, 165
AZ, EL = radians(45), radians(28)                       # viewing direction
RIGHT = (-sin(AZ), cos(AZ), 0)
UP = (-sin(EL) * cos(AZ), -sin(EL) * sin(AZ), cos(EL))
VIEW = (cos(EL) * cos(AZ), cos(EL) * sin(AZ), sin(EL))
dp = lambda a, b: sum(x * y for x, y in zip(a, b))
px = lambda p: (OX + R * dp(p, RIGHT), OY - R * dp(p, UP))
add = lambda p, v, k: tuple(a + k * b for a, b in zip(p, v))
N, A, B = (0, 0, 1), (1, 0, 0), (0, 1, 0)


def arc(p, q, n=16):
    """Quarter of a great circle from p to the perpendicular point q."""
    return [tuple(cos(pi / 2 * k / n) * a + sin(pi / 2 * k / n) * b for a, b in zip(p, q)) for k in range(n + 1)]


text(12, 18, "(a) sphere: the vector returns turned by 90°", anchor="start")
line([(OX + R * cos(k * pi / 36), OY + R * sin(k * pi / 36)) for k in range(72)], INK, 1.2, close=True)
front = [(cos(AZ + k * pi / 36), sin(AZ + k * pi / 36), 0) for k in range(-18, 19)]
line([px(p) for p in front], INK, 0.9, "3 3")
path = arc(N, A) + arc(A, B) + arc(B, N)
line([px(p) for p in path], INK, 2, fill=OCHRE, close=True, alpha=0.2)
minus = lambda v: tuple(-c for c in v)
L = 0.42
for k in (0, 5, 10):                                     # leg 1: the vector is the tangent, towards A
    p, t = arc(N, A)[k], tuple(cos(pi / 2 * k / 16) * a - sin(pi / 2 * k / 16) * b for a, b in zip(A, N))
    arrow(px(p), px(add(p, t, L)), BLUE, 2.4, 8)
for k in (0, 5, 11):                                     # leg 2: perpendicular to the equator
    p = arc(A, B)[k]
    arrow(px(p), px(add(p, minus(N), L)), BLUE, 2.4, 8)
for k in (0, 5, 10):                                     # leg 3: opposite to the motion
    p, t = arc(B, N)[k], tuple(sin(pi / 2 * k / 16) * a - cos(pi / 2 * k / 16) * b for a, b in zip(B, N))
    arrow(px(p), px(add(p, t, L)), BLUE, 2.4, 8)
arrow(px(N), px(add(N, B, L)), RED, 3, 10, "6 3")        # back at N
for p, s, dx, dy in ((N, "N", 0, 24), (A, "A", -13, 0), (B, "B", 13, 0)):
    dot(px(p), INK, 3.5)
    text(px(p)[0] + dx, px(p)[1] + dy, s, size=14)
text(px(N)[0] - 22, px(N)[1] - 20, "start", BLUE, "end", 12)
text(px(N)[0] + 22, px(N)[1] - 20, "end", RED, "start", 12)

# --- (b) flat triangle ---
text(385, 18, "(b) plane: the vector returns unchanged", anchor="start")
P = [(525, 60), (415, 235), (635, 235)]
line(P, INK, 2, fill=OCHRE, close=True, alpha=0.2)
for i in range(3):
    p, q = P[i], P[(i + 1) % 3]
    for s in (0, 1 / 3, 2 / 3):
        if i or s:
            x, y = p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])
            arrow((x, y), (x - 8, y + 44), BLUE, 2.4, 8)
x, y = P[0]
arrow((x, y), (x - 8, y + 44), BLUE, 3.4, 10)
arrow((x + 6, y + 2), (x - 2, y + 46), RED, 2, 8, "6 3")
for p, s, dx, dy in zip(P, "NAB", (0, -14, 14), (-9, 0, 0)):
    dot(p, INK, 3.5)
    text(p[0] + dx, p[1] + dy, s, size=14)
text(528, 300, "angle sum 180°, excess 0")
text(OX, 310, "angle sum 270°, excess 90°")
write(670, 325)
