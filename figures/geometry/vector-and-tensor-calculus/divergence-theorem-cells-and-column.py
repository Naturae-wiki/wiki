"""Two views of the divergence theorem: shared faces cancel; a column has only its two ends.

Used by content/geometry/vector-and-tensor-calculus/divergence-theorem.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/divergence-theorem-cells-and-column.py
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
# --- Left: 3 x 2 cells, each with outward arrows; opposite pairs at shared faces cancel ---
C, X0, Y0, NX, NY = 84, 34, 58, 3, 2
out.append(f'<rect x="{X0}" y="{Y0}" width="{NX * C}" height="{NY * C}" fill="{OCHRE}" fill-opacity=".12"/>')
grid = "".join(f"M{X0 + i * C} {Y0}v{NY * C}" for i in range(1, NX))
grid += "".join(f"M{X0} {Y0 + j * C}h{NX * C}" for j in range(1, NY))
out.append(f'<path d="{grid}" stroke="{INK}" stroke-dasharray="4 3"/>')
out.append(f'<rect x="{X0}" y="{Y0}" width="{NX * C}" height="{NY * C}" stroke="{INK}" stroke-width="2.5"/>')
for i in range(NX):
    for j in range(NY):
        mx, my = X0 + (i + .5) * C, Y0 + (j + .5) * C
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            outer = not (0 <= i + dx < NX and 0 <= j + dy < NY)
            fx, fy = mx + dx * C / 2, my + dy * C / 2
            s = 0 if outer else 9                 # shift the two opposite arrows apart
            ox, oy = -dy * s, dx * s
            color, w = (RED, 2.2) if outer else (BLUE, 1.4)
            out.append(arrow(fx - 11 * dx + ox, fy - 11 * dy + oy, fx + 15 * dx + ox, fy + 15 * dy + oy, color, w))
out.append(text(160, 18, "(a) cells: shared faces cancel", size=13))
out.append(text(150, 262, "red, thick: left over", RED, "end"))
out.append(text(170, 262, "blue, in pairs: cancel", BLUE, "start"))

# --- Right: a convex region cut by a thin vertical column ---
cx, cy, a, b, tilt = 490, 134, 118, 74, 0.25


def edge(x):
    """Lower and upper pixel rows of a tilted ellipse at pixel column x."""
    # ((u cos + v sin)/a)² + ((-u sin + v cos)/b)² = 1, with v positive upward
    u, c, s = x - cx, cos(tilt), sin(tilt)
    A = (s / a) ** 2 + (c / b) ** 2
    B = 2 * u * s * c * (1 / a ** 2 - 1 / b ** 2)
    D = sqrt(B * B - 4 * A * (u * u * ((c / a) ** 2 + (s / b) ** 2) - 1))
    return cy + (B + D) / (2 * A), cy + (B - D) / (2 * A)


def normal(x, y):
    """Outward unit normal (pixel axes) at a point of the ellipse."""
    u, v, c, s = x - cx, cy - y, cos(tilt), sin(tilt)
    e, g = (u * c + v * s) / a ** 2, (-u * s + v * c) / b ** 2
    n = (e * c - g * s, e * s + g * c)
    m = hypot(*n)
    return n[0] / m, -n[1] / m


out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{a}" ry="{b}" transform="rotate({-tilt * 180 / pi:.2f} {cx} {cy})" '
           f'fill="{OCHRE}" fill-opacity=".12" stroke="{INK}" stroke-width="2"/>')
xl, xr = 536, 558
(bl, tl), (br, tr) = edge(xl), edge(xr)
out.append(poly([(xl, bl), (xl, tl), (xr, tr), (xr, br), (xl, bl)],
                f'fill="{BLUE}" fill-opacity=".25" stroke="{BLUE}" stroke-width="1.5"'))
out.append(f'<path d="M{xl} {bl:.1f}V244M{xr} {br:.1f}V244" stroke="{INK}" stroke-width=".8" stroke-dasharray="3 3"/>')
out.append(f'<path d="M352 244H630" stroke="{INK}"/><path d="M{xl} 244H{xr}" stroke="{BLUE}" stroke-width="4"/>')
xm = (xl + xr) / 2
bm, tm = edge(xm)
for y, s in ((tm, "n (top)"), (bm, "n (bottom)")):
    nx, ny = normal(xm, y)
    out.append(arrow(xm, y, xm + 28 * nx, y + 28 * ny, RED, 2))
    out.append(text(xm + 28 * nx + 5, y + 28 * ny + (0 if ny < 0 else 8), s, RED, "start"))
out.append(text(xl - 8, tm + 24, f'z₂(x, y)', anchor="end"))
out.append(text(xl - 8, bm - 12, f'z₁(x, y)', anchor="end"))
out.append(text(xm, 262, f'dx dy', BLUE))
out.append(text(418, 150, "V", size=16))
out.append(text(450, 18, "(b) a column has two ends", size=13))
write(out, 660, 274)
