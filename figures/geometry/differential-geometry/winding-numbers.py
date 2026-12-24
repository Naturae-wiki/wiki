"""Three phase fields on a loop, with winding numbers 0, 1 and 2, and the phase along the loop.

Used by content/geometry/differential-geometry/topology-for-physicists.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/differential-geometry/winding-numbers.py
"""
from math import atan2, cos, pi, sin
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


FIELDS = [(0, "n = 0", lambda t: 0.9 * sin(t), INK, ""), (1, "n = 1", lambda t: t, BLUE, "8 3"),
          (2, "n = 2", lambda t: 2 * t, RED, "3 3")]
R, L = 62, 24
for i, (n, name, phase, color, dash) in enumerate(FIELDS):
    ox, oy = 112 + 222 * i, 122
    text(ox, 20, it("n") + f" = {n}", color, size=14)
    line([(ox + R * cos(k * pi / 24), oy - R * sin(k * pi / 24)) for k in range(48)], INK, 0.8, "2 3", close=True)
    for k in range(12):
        t = k * pi / 6
        x, y = ox + R * cos(t), oy - R * sin(t)
        c, s = L / 2 * cos(phase(t)), L / 2 * sin(phase(t))
        arrow((x - c, y + s), (x + c, y - s), color, 2, 8)
    if n:
        dot((ox, oy), color, 5, "#fff")
        text(ox, oy + 20, "core", color, size=12)
    # phase along the loop
    x0, y0, w, h = ox - 72, 350, 156, 56                 # h pixels per full turn
    line([(x0, y0 - 2.15 * h), (x0, y0 + 14), ], INK, 1)
    line([(x0, y0), (x0 + w, y0)], INK, 1)
    for m in (1, 2):
        line([(x0, y0 - m * h), (x0 + w, y0 - m * h)], INK, 0.6, "2 3")
        text(x0 - 6, y0 - m * h + 4, ("" if m == 1 else "4") + "2π"[(0 if m == 1 else 1):], anchor="end", size=12)
    text(x0 - 6, y0 + 4, "0", anchor="end", size=12)
    line([(x0 + w * k / 40, y0 - h * phase(2 * pi * k / 40) / (2 * pi)) for k in range(41)], color, 2.4, dash)
    text(x0 + w, y0 + 17, "2π", size=12)
    text(x0 + w / 2, y0 + 28, "position " + it("φ") + " on the loop", size=12)
text(12, 226, "phase α", anchor="start", size=12)
write(670, 390)
