"""Flux through the sides of one small box in three plane fields: spreading, shear and 1/r.

Used by content/geometry/vector-and-tensor-calculus/divergence.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/divergence-box-flux.py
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


S = 165                     # pixels per unit
A, B = 0.25, 0.75           # the box runs from A to B along x and y
N = 2000                    # midpoint rule for the flux through each side
PANELS = [
    ("(a) A = (2x, 2y)", lambda x, y: (2 * x, 2 * y), 0.075),
    ("(b) A = (y, 0)", lambda x, y: (y, 0.0), 0.22),
    ("(c) A = (x, y) / r²",
     lambda x, y: (x / (x * x + y * y), y / (x * x + y * y)), 0.075),
]


def fluxes(f):
    """Outward flux through the right, left, top and bottom sides."""
    h = (B - A) / N
    t = [A + (i + 0.5) * h for i in range(N)]
    return (sum(f(B, s)[0] for s in t) * h, -sum(f(A, s)[0] for s in t) * h,
            sum(f(s, B)[1] for s in t) * h, -sum(f(s, A)[1] for s in t) * h)


def signed(v):
    return "0" if abs(v) < 5e-4 else f"{v:+.2f}".replace("-", "−")


out = []
for k, (title, f, scale) in enumerate(PANELS):
    x0, y0 = 32 + 219 * k, 218                    # pixel position of the origin

    def p(x, y):
        return x0 + S * x, y0 - S * y

    (l, b), (r, t) = p(A, A), p(B, B)
    out.append(f'<rect x="{l:.1f}" y="{t:.1f}" width="{r - l:.1f}" height="{b - t:.1f}" '
               f'fill="{OCHRE}" fill-opacity=".14" stroke="{INK}" stroke-width="1.5"/>')
    ring = [(x, y) for x in (0, .25, .5, .75, 1) for y in (0, .25, .5, .75, 1) if x in (0, 1) or y in (0, 1)]
    faces = [(x, y) for x in (A, B) for y in (.375, .625)] + [(x, y) for y in (A, B) for x in (.375, .625)]
    for x, y in ring + faces:
        if (x, y) == (0, 0):
            continue
        u, v = (c * scale / 2 for c in f(x, y))
        if hypot(u, v) * S > 1.5:
            out.append(arrow(*p(x - u, y - v), *p(x + u, y + v), BLUE, 1.4, 5))
    out.append(f'<circle cx="{x0}" cy="{y0}" r="3" fill="{INK}"/>')
    q = fluxes(f)
    mx, my = p(0.5, 0.5)
    for (x, y), v in zip([(r - 21, my + 4), (l + 21, my + 4), (mx, t + 22), (mx, b - 14)], q):
        out.append(text(x, y, signed(v), RED, size=11))
    out.append(text(mx, 20, title, size=13))
    out.append(text(mx, 250, f"net outward flux: {signed(sum(q))}", RED))
    out.append(text(mx, 268, f"flux / area: {signed(sum(q) / (B - A) ** 2)}", RED))
write(out, 660, 280)
