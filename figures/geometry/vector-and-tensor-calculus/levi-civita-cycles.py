"""The Levi-Civita symbol as two cycles and as three 3x3 slices.

Used by content/geometry/vector-and-tensor-calculus/levi-civita-symbol.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/levi-civita-cycles.py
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


def eps(i, j, k):
    """Levi-Civita symbol for indices 1, 2, 3."""
    return (i - j) * (j - k) * (k - i) // 2


def cycle(cx, cy, order, color, dash, label):
    """Three numbered discs on a circle, joined by arrows in the given reading order."""
    r, spot = 52, {}
    for n in (1, 2, 3):                   # 1 on top, then clockwise
        a = -pi / 2 + (n - 1) * 2 * pi / 3
        spot[n] = a
    step = 1 if order == (1, 2, 3) else -1
    for n in order:
        a0 = spot[n] + step * 0.36
        a1 = spot[n] + step * (2 * pi / 3 - 0.36)
        pts = [(cx + r * cos(a0 + (a1 - a0) * k / 8), cy + r * sin(a0 + (a1 - a0) * k / 8)) for k in range(9)]
        line(pts[:-1], color, 2.2, dash)
        arrow(pts[-2], pts[-1], color, 2.2, 10)
    for n, a in spot.items():
        x, y = cx + r * cos(a), cy + r * sin(a)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        text(x, y + 5, n, size=14)
    text(cx, cy + 9, label, color, size=26)


text(20, 20, "(a) order of reading", anchor="start")
cycle(85, 110, (1, 2, 3), RED, "", "+1")
cycle(230, 110, (1, 3, 2), BLUE, "6 4", "−1")
text(85, 188, "123, 231, 312", RED)
text(230, 188, "132, 321, 213", BLUE)

text(330, 20, "(b) the 27 components", anchor="start")
C, TOP = 27, 62
for i in (1, 2, 3):
    x0 = 352 + (i - 1) * 105
    text(x0 + 1.5 * C, 42, it("i") + f" = {i}")
    for j in (1, 2, 3):
        for k in (1, 2, 3):
            v, x, y = eps(i, j, k), x0 + (k - 1) * C, TOP + (j - 1) * C
            fill = {1: RED, -1: BLUE, 0: "none"}[v]
            line([(x, y), (x + C, y), (x + C, y + C), (x, y + C)], INK, 0.7,
                 fill=fill, close=True, alpha=0.2)
            text(x + C / 2, y + C / 2 + 5, {1: "+1", -1: "−1", 0: "0"}[v],
                 {1: RED, -1: BLUE, 0: INK}[v], size=12)
    if i == 1:
        for n in (1, 2, 3):
            text(x0 - 9, TOP + (n - 0.5) * C + 4, n, size=11)
            text(x0 + (n - 0.5) * C, TOP + 3 * C + 15, n, size=11)
text(495, 180, "rows " + it("j") + ", columns " + it("k"))
write(660, 205)
