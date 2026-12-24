"""A unit square and circle carried for t = 0.4 by three flows: rotation, dilation, shear.

Used by content/geometry/differential-geometry/lie-derivative.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/differential-geometry/lie-derivative-dragged-square.py
"""
from math import atan2, cos, exp, pi, sin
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


T, S = 0.4, 78


def rot(x, y):
    return x * cos(T) - y * sin(T), x * sin(T) + y * cos(T)


def dil(x, y):
    return x * exp(T), y * exp(T)


def shear(x, y):
    return x + T * y, y


CASES = [("(a) rotation", "(−y, x)", rot, lambda x, y: (-y, x), "ℒg = 0", "lengths and angles kept"),
         ("(b) dilation", "(x, y)", dil, lambda x, y: (x, y), "ℒg = 2g", "lengths grow, angles kept"),
         ("(c) shear", "(y, 0)", shear, lambda x, y: (y, 0), "ℒg ≠ 0, ≠ λg", "angles change")]
SQ = [(-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)]
for i, (name, comp, flow, v, res, words) in enumerate(CASES):
    ox, oy = 112 + 222 * i, 140
    f = lambda p: (ox + S * p[0], oy - S * p[1])
    text(ox - 100, 18, f"{name}, {it('V')} = {comp}", anchor="start")
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            if v(a, b) != (0, 0):
                q = v(a, b)
                arrow(f((a, b)), f((a + 0.22 * q[0], b + 0.22 * q[1])), BLUE, 1.2, 6)
    line([f(p) for p in SQ], INK, 1.5, "5 3", close=True)
    line([f(flow(*p)) for p in SQ], RED, 2.4, fill=RED, close=True, alpha=0.12)
    line([f(flow(0.5 * cos(k * pi / 16), 0.5 * sin(k * pi / 16))) for k in range(32)], RED, 1.3, close=True)
    text(ox, 258, res.replace("g", it("g")), size=14)
    text(ox, 278, words, size=12)
write(670, 290)
