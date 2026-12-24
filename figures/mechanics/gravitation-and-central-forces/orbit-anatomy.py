"""Geometry of the two kinds of orbit.

Left: an ellipse with e = 0.6 and the lengths that describe it. Right: a hyperbola with e = 1.5
around the same kind of attracting centre, with its asymptotes, impact parameter and deflection.
Used by content/mechanics/gravitation-and-central-forces/orbits.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/orbit-anatomy.py
"""
from math import acos, asin, cos, degrees, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 312
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12.5" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s, sub=""):
    """Italic symbol, with an optional subscript (then the last thing in the label)."""
    low = f'<tspan dy="4" font-size="11">{sub}</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none", extra=""):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}{extra}/>')


def poly(pts, close=False):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.8, dash=""):
    """Line from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    path(poly([(x0, y0), (bx, by)]), color, width, dash)
    out.append(f'<path d="{poly([(x1, y1), (bx - 3.5 * uy, by + 3.5 * ux), (bx + 3.5 * uy, by - 3.5 * ux)], True)}" fill="{color}"/>')

# --- Left: ellipse ---
e, a = 0.6, 135
cx, cy = 160, 146
b, c = a * sqrt(1 - e * e), a * e
F = cx + c
path(poly([(cx + a * cos(k * pi / 40), cy - b * sin(k * pi / 40)) for k in range(80)], True), BLUE, 2.2)
path(f"M{cx - a} {cy}H{cx + a}", INK, 1, "2 3")
path(f"M{cx} {cy}V{cy + b:.1f}", GREEN, 1.8, "6 3")
path(f"M{cx} {cy + b:.1f}L{F} {cy}", RED, 1.8)
path(f"M{cx} {cy}H{F}", INK, 1.8)
path(f"M{F} {cy}V{cy - a * (1 - e * e):.1f}", OCHRE, 1.8, "2 3")
dot(F, cy, 6, OCHRE)
dot(cx, cy, 2.5)
text(cx - 7, cy + 58, it("b"), GREEN, "end")
text(cx + 50, cy + 60, it("a"), RED)
text(cx + 38, cy - 7, it("ea"), INK, "middle")
text(F + 7, cy - 38, it("p"), OCHRE)
text(F + 9, cy + 17, it("F"))
y = 276
path(f"M{cx - a} {y - 5}v10M{F} {y - 5}v10M{cx + a} {y - 5}v10M{cx - a} {y}H{cx + a}")
path(f"M{cx - a} {cy + 6}V{y - 8}M{F} {cy + 8}V{y - 8}M{cx + a} {cy + 6}V{y - 8}", INK, 0.7, "1 4")
text((cx - a + F) / 2, y + 18, it("r", "max"), INK, "middle")
text((F + cx + a) / 2, y + 18, it("r", "min"), INK, "middle")
text(12, 20, f"bound: {it('E')} &lt; 0, {it('e')} &lt; 1")

# --- Right: hyperbola, incoming horizontally from the left ---
e, a = 1.5, 62
b, p = a * sqrt(e * e - 1), a * (e * e - 1)
Fx, Fy = 480, 120
lim = acos(-1 / e)
tilt = lim - pi
pts = []
for k in range(-46, 47):
    th = 0.985 * lim * sin(k / 46 * pi / 2)
    r = p / (1 + e * cos(th))
    x, y = Fx + r * cos(th + tilt), Fy - r * sin(th + tilt)
    if x > 352 and y > 14:
        pts.append((x, y))
path(poly(pts), BLUE, 2.2)
Cx, Cy = Fx + a * e * cos(tilt), Fy - a * e * sin(tilt)   # where the asymptotes cross
dlt = 2 * asin(1 / e)
path(f"M352 {Cy:.1f}H648", INK, 1, "6 4")
L = (Cy - 14) / sin(dlt)
path(poly([(Cx, Cy), (Cx + L * cos(dlt), 14)]), INK, 1, "6 4")
path(f"M352 {Fy}H{Fx}", INK, 0.8, "1 4")
path(f"M400 {Fy + 1}V{Cy:.1f}M397 {Fy + 7}l3 -6l3 6M397 {Cy - 6:.1f}l3 6l3 -6", GREEN, 1.5)
rm = a * (e - 1)
path(poly([(Fx, Fy), (Fx + rm * cos(tilt), Fy - rm * sin(tilt))]), RED, 1.8)
path(poly([(Cx + 34 * cos(dlt * k / 10), Cy - 34 * sin(dlt * k / 10)) for k in range(11)]))
dot(Fx, Fy, 6, OCHRE)
text(Fx - 4, Fy - 12, it("F"), INK, "middle")
text(390, (Fy + Cy) / 2 + 4, it("b"), GREEN, "end")
text(Fx + 4, Fy + 23, it("r", "min"), RED, "end")
text(Cx + 34, Cy - 26, it("δ"))
arrow(356, Cy + 16, 400, Cy + 16, BLUE)
text(408, Cy + 21, it("v", "∞"), BLUE)
arrow(570, 70, 570 + 44 * cos(dlt), 70 - 44 * sin(dlt), BLUE)
text(584, 52, it("v", "∞"), BLUE)
text(352, 20, f"unbound: {it('E')} &gt; 0, {it('e')} &gt; 1")
text(500, 262, "dashed: asymptotes", INK, "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
