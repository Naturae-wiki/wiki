"""A 1-form counts the level lines a vector crosses; a 2-form gives a signed area.

Used by content/geometry/differential-geometry/differential-forms.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/differential-geometry/forms-as-counters.py
"""
from math import atan2, cos, sin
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


S = 52


def plane(ox, oy, nx, ny):
    f = lambda x, y: (ox + S * x, oy - S * y)
    arrow(f(-0.3, 0), f(nx, 0), INK, 1, 7)
    arrow(f(0, -0.3), f(0, ny), INK, 1, 7)
    text(f(nx, 0)[0] - 2, oy + 17, it("x"), size=14)
    text(ox - 12, f(0, ny)[1] + 8, it("y"), size=14)
    return f


# --- (a) alpha = dx + 2 dy: lines x + 2y = k ---
f = plane(40, 235, 5.0, 3.8)
text(12, 18, "(a) 1-form α = d" + it("x") + " + 2 d" + it("y"), anchor="start")
for k in range(0, 7):
    ends = [(x, (k - x) / 2) for x in (0, 3.6)]
    pts = []
    for x, y in ends:                                    # clip to 0 <= y <= 3
        y2 = min(max(y, 0), 3)
        pts.append((k - 2 * y2, y2))
    if pts[0] != pts[1]:
        line([f(*pts[0]), f(*pts[1])], BLUE, 1.2, "5 3")
    x, y = pts[0]
    if k:
        text(f(x, y)[0] - 7, f(x, y)[1] - 4, str(k), BLUE, size=12)
arrow(f(0, 0), f(3, 1), RED, 2.8, 11)
for k in range(1, 6):
    dot(f(3 * k / 5, k / 5), RED, 3)
text(f(3.75, 1)[0], f(3, 1)[1] + 4, it("V") + " = (3, 1)", RED, "start")
text(f(2.1, 0)[0], 275, "α(" + it("V") + ") = 3 + 2·1 = 5 lines crossed", RED)

# --- (b) dx ^ dy (V, W) ---
g = plane(385, 235, 4.9, 3.8)
text(357, 18, "(b) 2-form d" + it("x") + " ∧ d" + it("y"), anchor="start")
V, W = (3, 1), (1, 2)
line([g(0, 0), g(*V), g(4, 3), g(*W)], INK, 1, "4 3", OCHRE, True, 0.25)
arrow(g(0, 0), g(*V), RED, 2.8, 11)
arrow(g(0, 0), g(*W), GREEN, 2.8, 11, "8 3")
text(g(*V)[0] + 8, g(*V)[1] + 6, it("V") + " = (3, 1)", RED, "start")
text(g(0.1, 0)[0], g(0, 2.4)[1], it("W") + " = (1, 2)", GREEN, "start")
text(*g(2, 1.42), "area 5")
arc = [g(0.75 * cos(a), 0.75 * sin(a)) for a in [0.42 + 0.06 * k for k in range(9)]]
line(arc, INK, 1.4)
arrow(arc[-2], g(0.75 * cos(1.0), 0.75 * sin(1.0)), INK, 1.4, 7)
text(g(2.1, 0)[0], 275, "3·2 − 1·1 = +5;  exchanged: −5")
write(670, 290)
