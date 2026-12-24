"""A small paddle wheel carried along by three plane flows; it turns at half the curl.

Used by content/geometry/vector-and-tensor-calculus/curl.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/curl-paddle-wheels.py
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


S = 82                      # pixels per unit
WHEEL = 15                  # wheel radius in pixels


def wheel(x, y, angle):
    """Paddle wheel at a pixel position; the marked blade points along `angle`."""
    out = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{WHEEL + 3}" fill="#fff" stroke="{INK}" stroke-width=".8"/>'
    d = ""
    for q in range(1, 4):
        a = angle + q * pi / 2
        d += f"M{x:.1f} {y:.1f}l{WHEEL * cos(a):.1f} {-WHEEL * sin(a):.1f}"
    out += f'<path d="{d}" stroke="{INK}" stroke-width="1.5"/>'
    tx, ty = x + (WHEEL - 3) * cos(angle), y - (WHEEL - 3) * sin(angle)
    return (out + f'<path d="M{x:.1f} {y:.1f}L{tx:.1f} {ty:.1f}" stroke="{RED}" stroke-width="3"/>'
            f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="4" fill="{RED}"/>')


# title, velocity, arrow scale, radii (or heights) of the arrows, curl text
PANELS = [
    ("(a) rigid rotation", lambda x, y: (-y, x), .42, "curl = 2Ω: turns with the flow"),
    ("(b) shear flow", lambda x, y: (y, 0), .5, "curl = −γ: turns clockwise"),
    ("(c) vortex, speed ∝ 1/r", lambda x, y: (-y / (x * x + y * y), x / (x * x + y * y)), .17,
     "curl = 0: does not turn"),
]
out = []
for k, (title, f, scale, note) in enumerate(PANELS):
    cx, cy = 110 + 220 * k, 128

    def p(x, y):
        return cx + S * x, cy - S * y

    if k == 1:
        points = [(x, y) for y in (-1, -.5, 0.22, 1) for x in (-.7, 0, .7)]
        out.append(f'<path d="M{cx - 95} {cy}h190" stroke="{INK}" stroke-width=".8" stroke-dasharray="4 4"/>')
    else:
        points = [(r * cos(a), r * sin(a)) for r in (.36, 1.13)
                  for a in ((i + .5) * pi / (2 if r < 1 else 4) for i in range(4 if r < 1 else 8))]
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{.75 * S:.1f}" stroke="{INK}" stroke-width=".8" '
                   'stroke-dasharray="4 4"/>')
        out.append(f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{INK}"/>')
    for x, y in points:
        u, v = (c * scale / 2 for c in f(x, y))
        out.append(arrow(*p(x - u, y - v), *p(x + u, y + v), BLUE, 1.4, 5))
    if k == 1:
        y = 0.6                                   # carried at speed γy, turning at -γ/2
        for i in range(4):
            gt = i * 1.9 / y / 3
            out.append(wheel(*p(-.95 + y * gt, y), -gt / 2))
    else:
        for i in range(4):                        # orbit angle i*90°, starting at the right
            a = i * pi / 2
            out.append(wheel(*p(.75 * cos(a), .75 * sin(a)), a if k == 0 else 0))
    out.append(text(cx, 18, title, size=13))
    out.append(text(cx, 254, note, RED))
write(out, 660, 266)
