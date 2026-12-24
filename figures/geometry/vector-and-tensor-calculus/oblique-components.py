"""Contravariant and covariant components of one vector on oblique axes.

Used by content/geometry/vector-and-tensor-calculus/covariance-and-contravariance.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/oblique-components.py
"""
from math import atan2, cos, radians, sin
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


def text(x, y, s, color=INK, anchor="middle", size=13):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
               f'fill="{color}">{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i, up=False):
    """Italic symbol with a subscript (or superscript)."""
    d = -5 if up else 4
    return f'{it(s)}<tspan dy="{d}" font-size="10">{i}</tspan><tspan dy="{-d}"> </tspan>'


def write(w, h):
    top = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([top, *out, "</svg>"]) + "\n", encoding="utf-8")


E = [(1.0, 0.0), (cos(radians(60)), sin(radians(60)))]     # unit basis vectors, 60 degrees apart
UP = (2.0, 1.5)                                             # contravariant components
dot = lambda a, b: a[0] * b[0] + a[1] * b[1]
G = [[dot(a, b) for b in E] for a in E]
DOWN = tuple(sum(G[i][j] * UP[j] for j in (0, 1)) for i in (0, 1))
VEC = tuple(UP[0] * E[0][k] + UP[1] * E[1][k] for k in (0, 1))
S = 78


def panel(ox, oy, kind):
    px = lambda p: (ox + S * p[0], oy - S * p[1])
    along = lambda n, c: px((c * E[n][0], c * E[n][1]))
    for n in (0, 1):
        line([px((0, 0)), along(n, 3.35 if n == 0 else 3.1)], INK, 0.9)
    comp = UP if kind == "up" else DOWN
    color = RED if kind == "up" else BLUE
    for n in (0, 1):
        tip = along(n, comp[n])
        line([px((0, 0)), tip], color, 5)
        line([tip, px(VEC)], color, 1.5, "5 4")
        if kind == "down":                                  # right-angle mark at the foot
            back = (-E[n][0], -E[n][1])
            d = (VEC[0] - comp[n] * E[n][0], VEC[1] - comp[n] * E[n][1])
            size = dot(d, d) ** 0.5
            d = (d[0] / size, d[1] / size)
            foot, m = (comp[n] * E[n][0], comp[n] * E[n][1]), 0.13
            line([px((foot[0] + m * a[0] + m * b[0], foot[1] + m * a[1] + m * b[1]))
                  for a, b in ((back, (0, 0)), (back, d), (d, (0, 0)))], INK, 1)
    for n in (0, 1):
        arrow(px((0, 0)), along(n, 1), INK, 2, 9)
    arrow(px((0, 0)), px(VEC), GREEN, 2.6, 10)
    x, y = px(VEC)
    text(x + 8, y - 4, "v", GREEN, "start", 15)
    x, y = along(0, 0.5)
    text(x, y + 20, sub("e", 1))
    x, y = along(1, 0.55)
    text(x - 12, y - 2, sub("e", 2), anchor="end")
    x, y = along(0, comp[0])
    text(x, y + 20, f'{sub("v", 1, kind == "up")} = {comp[0]:g}', color)
    x, y = along(1, comp[1])
    text(x - 10, y - 2, f'{sub("v", 2, kind == "up")} = {comp[1]:g}', color, "end")


text(20, 20, "(a) contravariant: parallel to the axes", anchor="start")
panel(48, 255, "up")
text(350, 20, "(b) covariant: perpendicular feet", anchor="start")
panel(378, 255, "down")
write(660, 290)
