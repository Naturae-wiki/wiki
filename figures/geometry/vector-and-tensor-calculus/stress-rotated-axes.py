"""One state of plane stress seen in two sets of axes.

Used by content/geometry/vector-and-tensor-calculus/cartesian-tensors.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/stress-rotated-axes.py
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


S = [[80.0, 30.0], [30.0, 20.0]]          # stress components in MPa, original axes
ANGLE = 22.5                              # rotation of the axes, degrees
SCALE = 0.95                              # pixels per MPa
HALF = 40                                 # half side of the square element
GAP = HALF + 14                           # where the normal-stress arrows start


def rotated(deg):
    """T' = R T R^T for axes turned anticlockwise by deg."""
    c, s = cos(radians(deg)), sin(radians(deg))
    r = [[c, s], [-s, c]]
    return [[sum(r[i][k] * r[j][l] * S[k][l] for k in (0, 1) for l in (0, 1)) for j in (0, 1)]
            for i in (0, 1)]


def element(cx, cy, deg, names):
    """Square element with sides along axes turned by deg, and the traction components on its faces."""
    a, t = radians(deg), rotated(deg)
    e = [(cos(a), sin(a)), (-sin(a), cos(a))]
    at = lambda u, v: (cx + u * e[0][0] + v * e[1][0], cy - u * e[0][1] - v * e[1][1])
    line([at(-HALF, -HALF), at(HALF, -HALF), at(HALF, HALF), at(-HALF, HALF)], INK, 1.5,
         fill=INK, alpha=0.05, close=True)
    for sign in (1, -1):
        arrow(at(sign * GAP, 0), at(sign * (GAP + SCALE * t[0][0]), 0), RED, 2.4)
        arrow(at(0, sign * GAP), at(0, sign * (GAP + SCALE * t[1][1])), BLUE, 2.4, 5 if deg else 8)
        if abs(t[0][1]) > 1e-9:
            half = SCALE * t[0][1]
            for f in (lambda u: at(sign * (HALF + 7), sign * u), lambda u: at(sign * u, sign * (HALF + 7))):
                arrow(f(-half), f(half), GREEN, 2, 7, "4 2")
    for n, (dx, dy) in enumerate(e):
        o = (cx - 125, cy + 125)
        arrow(o, (o[0] + 38 * dx, o[1] - 38 * dy), INK, 1.3, 7)
        text(o[0] + 50 * dx + (3 if n == 0 else 0), o[1] - 50 * dy + 4, names[n], size=12)
    return at, t


at, t = element(170, 145, 0, [sub("x", 1), sub("x", 2)])
text(285, 133, f"{t[0][0]:.0f}", RED)
text(182, 80, f"{t[1][1]:.0f}", BLUE, "start")
text(225, 112, f"{t[0][1]:.0f}", GREEN, "start")
text(170, 20, "(a) original axes")
at, t = element(500, 145, ANGLE, [sub("x′", 1), sub("x′", 2)])
text(598, 88, f"{t[0][0]:.1f}", RED, "end")
text(488, 91, f"{t[1][1]:.1f}", BLUE, "start")
text(500, 20, "(b) axes turned by 22.5°")
text(540, 272, "no shear component", GREEN)
text(200, 272, "stresses in MPa")
write(660, 290)
