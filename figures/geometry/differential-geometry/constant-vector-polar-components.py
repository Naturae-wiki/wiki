"""A constant vector field on a circle, with its changing polar components.

Used by content/geometry/differential-geometry/connections-and-covariant-derivative.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/differential-geometry/constant-vector-polar-components.py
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


R, S = 2.0, 88
f = lambda x, y: (50 + S * x, 252 - S * y)
text(12, 18, "(a) one constant vector, a turning basis", anchor="start")
line([f(0, 0), f(2.95, 0)], INK, 0.8)
line([f(0, 0), f(0, 2.25)], INK, 0.8)
line([f(R * cos(radians(3 * k)), R * sin(radians(3 * k))) for k in range(31)], INK, 1, "2 3")
for d in (0, 30, 60, 90):
    c, s = cos(radians(d)), sin(radians(d))
    p = (R * c, R * s)
    arrow(f(*p), f(p[0] + 0.38 * c, p[1] + 0.38 * s), BLUE, 1.6, 7)
    arrow(f(*p), f(p[0] - 0.38 * s, p[1] + 0.38 * c), GREEN, 1.6, 7, "4 2")
    arrow(f(*p), f(p[0] + 0.75, p[1]), RED, 2.8, 10)
    dot(f(*p), INK, 3)
    text(*f(1.68 * c + 0.06, 1.68 * s + 0.05), f"{d}°", size=12)
text(f(2.6, 0)[0], f(0, 0)[1] + 17, it("V"), RED, size=14)
text(f(1.95, 1.3)[0] + 14, f(0, 1.48)[1], it("r") + " direction", BLUE, "start", 12)
text(f(1.40, 0)[0], f(0, 1.28)[1], it("φ") + " direction", GREEN, "end", 12)

# --- (b) the components, with r = 2 m ---
X0, X1, Y0, Y1 = 420, 648, 232, 40
u = lambda d: X0 + (X1 - X0) * d / 90
v = lambda c: Y0 - (Y0 - Y1) * (c + 0.6) / 1.7
text(385, 18, "(b) its components at " + it("r") + " = 2", anchor="start")
line([(X0, Y1), (X0, Y0), (X1, Y0)], INK, 1)
line([(X0, v(0)), (X1, v(0))], INK, 0.7, "2 3")
for d in (0, 30, 60, 90):
    line([(u(d), Y0), (u(d), Y0 + 4)], INK, 1)
    text(u(d), Y0 + 18, f"{d}°", size=12)
for c in (-0.5, 0, 0.5, 1):
    line([(X0, v(c)), (X0 - 4, v(c))], INK, 1)
    text(X0 - 8, v(c) + 4, f"{c:g}".replace("-", "−"), anchor="end", size=12)
text((X0 + X1) / 2, Y0 + 37, "angle " + it("φ"))
line([(u(3 * k), v(cos(radians(3 * k)))) for k in range(31)], BLUE, 2.4)
line([(u(3 * k), v(-sin(radians(3 * k)) / R)) for k in range(31)], GREEN, 2.4, "7 3")
sup = lambda i: it("V") + f'<tspan dy="-5" font-size="11">{i}</tspan><tspan dy="5"> </tspan>'
text(u(50), v(0.78), sup("r") + "= cos " + it("φ"), BLUE, "start")
text(u(3), v(-0.52), sup("φ") + "= −(sin " + it("φ") + ")/" + it("r"), GREEN, "start")
write(670, 285)
