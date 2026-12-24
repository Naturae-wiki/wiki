"""Green's theorem: integrating over a strip leaves its two ends; the area formula sums triangles.

Used by content/geometry/vector-and-tensor-calculus/greens-theorem.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/greens-theorem-strip-and-sector.py
"""
from math import atan2, cos, hypot, pi, sin, sqrt  # noqa: F401
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py


def arrow(x0, y0, x1, y1, color=INK, width=1.5, head=6):
    """Straight arrow between two pixel points."""
    a = atan2(y1 - y0, x1 - x0)
    bx, by = x1 - head * cos(a), y1 - head * sin(a)
    sx, sy = 0.45 * head * sin(a), 0.45 * head * cos(a)
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="{width}"/>'
            f'<path d="M{x1:.1f} {y1:.1f}L{bx + sx:.1f} {by - sy:.1f}L{bx - sx:.1f} {by + sy:.1f}z" '
            f'fill="{color}"/>')


def text(x, y, s, color=INK, anchor="middle", size=12):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{s}</text>'


def poly(points, extra):
    return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in points)}" {extra}/>'


def write(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


out = []


def closed(cx, cy, sx, sy, phase):
    """Smooth closed convex curve, counterclockwise as seen, as pixel points."""
    pts = []
    for i in range(72):
        t = i * pi / 36
        pts.append((cx + sx * cos(t) + 8 * cos(2 * t + phase), cy - sy * sin(t) - 6 * sin(2 * t + phase)))
    return pts


def curve(pts):
    return poly(pts + pts[:1], f'fill="{OCHRE}" fill-opacity=".14" stroke="{INK}" stroke-width="2"')


def crossing(pts, x):
    """Rows where the vertical line at pixel column x meets the curve: (lower, upper)."""
    rows = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        if (x1 - x) * (x2 - x) <= 0 and x1 != x2:
            rows.append(y1 + (y2 - y1) * (x - x1) / (x2 - x1))
    return max(rows), min(rows)


def along(pts, i, color=INK):
    """Arrowhead showing the direction of travel at point i."""
    (x0, y0), (x1, y1) = pts[i - 1], pts[(i + 1) % len(pts)]
    return arrow(x0, y0, x1, y1, color, 2, 11)


# --- Left: vertical strip ---
P = closed(182, 122, 98, 70, 0.4)
out.append(f'<path d="M40 232V32M40 232H310" stroke="{INK}"/>')
out.append(curve(P))
xl, xr = 196, 214
(bl, tl), (br, tr) = crossing(P, xl), crossing(P, xr)
out.append(poly([(xl, bl), (xl, tl), (xr, tr), (xr, br), (xl, bl)],
                f'fill="{BLUE}" fill-opacity=".25" stroke="{BLUE}" stroke-width="1.2"'))
out.append(f'<path d="M{xl} {bl:.1f}V232M{xr} {br:.1f}V232" stroke="{INK}" stroke-width=".8" stroke-dasharray="3 3"/>')
out.append(arrow(xl - 6, bl, xr + 8, br + (br - bl) * .5, RED, 3, 10))
out.append(arrow(xr + 6, tr, xl - 8, tl + (tl - tr) * .5, RED, 3, 10))
out.append(text(205, 248, f'dx', BLUE))
xa, xb = min(P)[0], max(P)[0]
for x, s in ((xa, "a"), (xb, "b")):
    y = min(P if s == "a" else [(-u, v) for u, v in P])[1]
    out.append(f'<path d="M{x:.1f} {y:.1f}V232" stroke="{INK}" stroke-width=".8" stroke-dasharray="3 3"/>')
    out.append(text(x, 248, s))
out.append(text(190, bl - 14, f'y₁(x)', anchor="end"))
out.append(text(190, tl + 24, f'y₂(x)', anchor="end"))
out.append(text(128, 126, "D", size=16))
out.append(along(P, 5))
out.append(along(P, 34))
out.append(text(305, 226, "x"))
out.append(text(50, 40, "y"))
out.append(text(175, 18, "(a) a strip ends on the curve twice", size=13))

# --- Right: thin triangle from the origin ---
Q = closed(512, 116, 88, 62, 0.4)
ox, oy = 372, 232
out.append(f'<path d="M{ox} {oy}V32M{ox} {oy}H645" stroke="{INK}"/>')
out.append(curve(Q))
i, j = 4, 9                                       # far side: moving counterclockwise adds area
out.append(poly([(ox, oy), Q[i], Q[j], (ox, oy)], f'fill="{BLUE}" fill-opacity=".22" stroke="{BLUE}"'))
m, n = 38, 34                                     # near side: moving clockwise about O takes it away
out.append(poly([(ox, oy), Q[n], Q[m], (ox, oy)],
                f'fill="{RED}" fill-opacity=".3" stroke="{RED}" stroke-dasharray="3 2"'))
out.append(arrow(*Q[i], *Q[j], BLUE, 3, 10))
out.append(arrow(*Q[n], *Q[m], RED, 3, 10))
out.append(text(Q[j][0] + 12, Q[j][1] - 8, "+", BLUE, "start", 18))
out.append(text(Q[36][0] - 14, Q[36][1] + 2, "−", RED, "end", 18))
out.append(along(Q, 20))
out.append(along(Q, 56))
out.append(text(ox - 10, oy + 14, "O"))
out.append(text(640, 226, "x"))
out.append(text(ox + 10, 40, "y"))
out.append(text(508, 18, "(b) signed triangles add up to the area", size=13))
write(out, 660, 258)
