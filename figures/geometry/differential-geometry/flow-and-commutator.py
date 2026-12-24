"""The flow of a rotation field, and the gap left by two flows that do not commute.

Used by content/geometry/differential-geometry/vector-fields-on-manifolds.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/differential-geometry/flow-and-commutator.py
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


# --- (a) rotation field V = -y d/dx + x d/dy and its flow ---
S = 52


def a(x, y):
    return 160 + S * x, 170 - S * y


text(12, 18, "(a) a field and its flow", anchor="start")
for r in (0.75, 1.5):
    line([a(r * cos(k * pi / 24), r * sin(k * pi / 24)) for k in range(48)], INK, 0.8, "2 3", close=True)
for i in range(-2, 3):
    for j in range(-2, 3):
        if i or j:
            arrow(a(i, j), a(i - 0.3 * j, j + 0.3 * i), BLUE, 1.4, 6)
dot(a(0, 0), BLUE, 3)
line([a(1.5 * cos(radians(3 * k)), 1.5 * sin(radians(3 * k))) for k in range(20)], RED, 3)
arrow(a(1.5 * cos(radians(55)), 1.5 * sin(radians(55))), a(1.5 * cos(radians(61)), 1.5 * sin(radians(61))), RED, 3, 9)
p = a(1.5, 0)
dot(p, RED)
text(p[0] + 9, p[1] + 17, it("p"), RED, "start", 14)
q = a(1.5 * cos(radians(60)), 1.5 * sin(radians(60)))
text(q[0] + 6, q[1] - 11, it("φ") + '<tspan dy="4" font-size="11">t</tspan><tspan dy="-4">(</tspan>' + it("p") + ")", RED, "start", 14)

# --- (b) V = d/dx for s = 1, W = x d/dy for t = 0.5, then both backwards ---
X0, SS, T = 1.0, 1.0, 0.5
U = 130


def b(x, y):
    return 370 + U * (x - 0.35), 262 - U * y


text(345, 18, "(b) two flows that do not commute", anchor="start")
line([b(0.35, 0), b(2.45, 0)], INK, 0.8)
for x, y in ((0.5, 0.2), (0.5, 0.6), (1.6, 0.38)):        # the field W grows with x
    arrow(b(x, y), b(x, y + 0.2 * x), GREEN, 1.2, 6, "3 2")
pts = [(X0, 0), (X0 + SS, 0), (X0 + SS, T * (X0 + SS)), (X0, T * (X0 + SS)), (X0, T * (X0 + SS) - T * X0)]
for k in range(4):
    arrow(b(*pts[k]), b(*pts[k + 1]), (BLUE, GREEN)[k % 2], 2.4, 10, "" if k % 2 == 0 else "7 3")
arrow(b(*pts[0]), b(X0, T - 0.03), RED, 3.2, 10)
dot(b(*pts[0]))
dot(b(*pts[4]), INK, 4.5, "#fff")
text(b(1.5, 0)[0], b(0, 0)[1] + 18, "1: along " + it("V"), BLUE)
text(b(2, 0.6)[0] + 7, b(0, 0.6)[1], "2: along " + it("W"), GREEN, "start", 12)
text(b(1.5, 1)[0], b(0, 1)[1] - 8, "3: back along " + it("V"), BLUE)
text(b(1, 0.75)[0] + 8, b(0, 0.75)[1], "4: back along " + it("W"), GREEN, "start", 12)
text(b(1, 0.25)[0] + 10, b(0, 0.25)[1] + 4, "gap = " + it("st") + " [" + it("V") + ", " + it("W") + "]", RED, "start")
text(b(1, 0)[0], b(0, 0)[1] + 18, "start")
write(670, 325)
