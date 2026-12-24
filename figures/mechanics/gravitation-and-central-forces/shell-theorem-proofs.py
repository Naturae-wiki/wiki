"""The two ideas behind the shell theorem.

Left: the shell cut into rings, all points of a ring being at the same distance from the outside mass.
Right: Newton's double cone through an inside point, whose two patches pull equally.
Used by content/mechanics/gravitation-and-central-forces/shell-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/shell-theorem-proofs.py
"""
from math import cos, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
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

# --- Left: ring at polar angle theta ---
cx, cy, R, s, th = 105, 150, 85, 215, radians(55)
path(f"M{cx - R} {cy}a{R} {R} 0 1 0 {2 * R} 0a{R} {R} 0 1 0 {-2 * R} 0", INK, 1.5)
band = [(cx + R * cos(radians(d)), cy - R * sin(radians(d))) for d in range(51, 60, 2)]
band += [(x, 2 * cy - y) for x, y in reversed(band)]
path(poly(band, True), OCHRE, 1, "", OCHRE, ' fill-opacity="0.35"')
rx, ry = cx + R * cos(th), cy - R * sin(th)
path(f"M{cx} {cy}H{cx + s}", INK, 1, "5 3")
path(poly([(cx, cy), (rx, ry)]), BLUE, 1.6)
path(poly([(rx, ry), (cx + s, cy)]), RED, 1.6)
path(poly([(cx + 24 * cos(th * k / 8), cy - 24 * sin(th * k / 8)) for k in range(9)]))
dot(cx, cy, 3)
dot(cx + s, cy, 5)
text(cx + 28, cy - 12, it("θ"))
text(cx + 14, cy - 45, it("R"), BLUE, "end")
text(255, 104, it("ℓ"), RED)
text(235, cy + 17, it("s"))
text(cx + s, cy + 21, it("m"), INK, "middle")
text(rx + 10, 243, "ring: all of it at", OCHRE)
text(rx + 10, 259, f"distance {it('ℓ')} from {it('m')}", OCHRE)
text(20, 24, "mass outside: add up rings")

# --- Right: double cone through an inside point ---
cx, cy, R = 520, 160, 105
Px, Py = 548, 128
path(f"M{cx - R} {cy}a{R} {R} 0 1 0 {2 * R} 0a{R} {R} 0 1 0 {-2 * R} 0", INK, 1.5)


def hit(deg):
    """Distance from P to the shell in the direction deg (counterclockwise, y up)."""
    ux, uy = cos(radians(deg)), -sin(radians(deg))
    b = (Px - cx) * ux + (Py - cy) * uy
    return -b + sqrt(b * b - (Px - cx) ** 2 - (Py - cy) ** 2 + R * R)


def patch(mid, color):
    edge = []
    for d in range(-8, 9, 2):
        q = hit(mid + d)
        edge.append((Px + q * cos(radians(mid + d)), Py - q * sin(radians(mid + d))))
    path(poly([(Px, Py)] + edge, True), color, 1, "", color, ' fill-opacity="0.18"')
    path(poly(edge), color, 5)


patch(25, BLUE)
patch(205, RED)
dot(Px, Py, 4)
text(Px - 2, Py - 11, it("P"), INK, "middle")
text(592, 126, it("ℓ", "1"), BLUE)
text(476, 138, it("ℓ", "2"), RED)
text(376, 24, "mass inside: opposite patches cancel")
text(652, 72, f"mass ∝ {it('ℓ')}₁²", BLUE, "end")
text(414, 244, f"mass ∝ {it('ℓ')}₂²", RED, "end")
text(cx, 288, f"pull ∝ mass / {it('ℓ')}²: the same from both", INK, "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
