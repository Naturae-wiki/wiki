"""Two stereographic charts of the sphere, in the plane y = 0.

Used by content/geometry/differential-geometry/manifolds.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/differential-geometry/stereographic-charts.py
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


S = 84


def panel(ox, oy, pole, color, dash, title, names):
    """Project two points of the circle x^2 + z^2 = 1 from (0, pole) onto the line z = 0."""
    px = lambda x, z: (ox + S * x, oy - S * z)
    line([px(-1.7, 0), px(2.05, 0)], INK, 1)
    line([px(cos(2 * pi * k / 60), sin(2 * pi * k / 60)) for k in range(60)], INK, 1.8, close=True)
    x, y = px(0, pole)
    for n, lat in enumerate((30, -20)):
        a = radians(lat)
        p = (cos(a) * (1 if n == 0 else -1), sin(a))
        u = p[0] / (1 - pole * p[1])                        # chart coordinate of p
        line([(x, y), px(*(p if abs(u) < abs(p[0]) else (u, 0)))], color, 1.6, dash)
        line([(x, y), px(u, 0)], color, 1.6, dash)
        cx, cy = px(*p)
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" fill="{INK}"/>')
        text(cx + (9 if n == 0 else -9), cy + (-6 if n == 0 else 12), it("pq"[n]), size=14,
             anchor="start" if n == 0 else "end")
        cx, cy = px(u, 0)
        out.append(f'<rect x="{cx - 4:.1f}" y="{cy - 4:.1f}" width="8" height="8" fill="{color}"/>')
        text(cx + {(1, 1): 20, (0, -1): -18}.get((n, pole), 0),
             cy + (20 if pole > 0 else -11), f"{u:.2f}".replace("-", "−"), color, size=12)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#fff" stroke="{color}" stroke-width="2"/>')
    text(x, y + (-11 if pole > 0 else 20), names[0], color)
    text(ox + 2.05 * S, oy + (-8 if pole > 0 else 17), it(names[1]), color, "end", 14)
    text(ox - 1.7 * S, 18, title, anchor="start")


panel(152, 152, 1, RED, "", "(a) chart from the north pole", ("N", "u"))
panel(480, 152, -1, BLUE, "6 4", "(b) chart from the south pole", ("S", "u′"))
write(660, 275)
