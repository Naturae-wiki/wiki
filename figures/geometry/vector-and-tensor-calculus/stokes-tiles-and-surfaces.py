"""Stokes' theorem: circulations of neighbouring tiles cancel, and surfaces with one rim agree.

Used by content/geometry/vector-and-tensor-calculus/stokes-theorem.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-and-tensor-calculus/stokes-tiles-and-surfaces.py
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
# --- Left: 3 x 3 tiles, each with a counterclockwise loop of four arrows ---
C, X0, Y0, N, IN = 68, 58, 34, 3, 8
out.append(f'<rect x="{X0}" y="{Y0}" width="{N * C}" height="{N * C}" fill="{OCHRE}" fill-opacity=".12"/>')
for i in range(N):
    for j in range(N):
        mx, my, q = X0 + (i + .5) * C, Y0 + (j + .5) * C, C / 2 - IN
        # direction of travel (tx, ty) along the side on the (nx, ny) side; pixel y points down
        for nx, ny in ((1, 0), (0, -1), (-1, 0), (0, 1)):
            tx, ty = ny, -nx
            if not (0 <= i + nx < N and 0 <= j + ny < N):
                continue
            x, y = mx + nx * q, my + ny * q
            out.append(arrow(x - 17 * tx, y - 17 * ty, x + 17 * tx, y + 17 * ty, BLUE, 1.3, 5))
grid = "".join(f"M{X0 + i * C} {Y0}v{N * C}M{X0} {Y0 + i * C}h{N * C}" for i in range(1, N))
out.append(f'<path d="{grid}" stroke="{INK}" stroke-width=".8" stroke-dasharray="4 3"/>')
E = N * C
out.append(f'<rect x="{X0}" y="{Y0}" width="{E}" height="{E}" stroke="{RED}" stroke-width="2.5"/>')
for i in range(N):
    t = (i + .5) * C
    out.append(arrow(X0 + t - 9, Y0 + E, X0 + t + 9, Y0 + E, RED, 2.5, 10))
    out.append(arrow(X0 + t + 9, Y0, X0 + t - 9, Y0, RED, 2.5, 10))
    out.append(arrow(X0 + E, Y0 + t + 9, X0 + E, Y0 + t - 9, RED, 2.5, 10))
    out.append(arrow(X0, Y0 + t - 9, X0, Y0 + t + 9, RED, 2.5, 10))
out.append(text(160, 18, "(a) tiles: inner edges cancel", size=13))
out.append(text(150, 262, "red, thick: rim C", RED, "end"))
out.append(text(170, 262, "blue, in pairs: cancel", BLUE, "start"))

# --- Right: a flat disc and a dome with the same rim, seen obliquely ---
cx, cy, R, r, top = 490, 190, 112, 30, 104
out.append(f'<path d="M{cx - R} {cy}A{R} {top} 0 0 1 {cx + R} {cy}A{R} {r} 0 0 1 {cx - R} {cy}z" '
           f'fill="{BLUE}" fill-opacity=".14" stroke="{BLUE}" stroke-width="1.8"/>')
out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{R}" ry="{r}" fill="{OCHRE}" fill-opacity=".35"/>')
for s in (.38, .72):                               # parallels of the dome, front halves
    w, yy = R * sqrt(1 - s * s), cy - top * s
    out.append(f'<path d="M{cx - w:.1f} {yy:.1f}A{w:.1f} {r * w / R:.1f} 0 0 0 {cx + w:.1f} {yy:.1f}" '
               f'stroke="{BLUE}" stroke-width="1" stroke-dasharray="5 3"/>')
out.append(f'<path d="M{cx - R} {cy}A{R} {r} 0 0 1 {cx + R} {cy}" stroke="{RED}" stroke-width="1.5" '
           'stroke-dasharray="5 4"/>')
out.append(f'<path d="M{cx - R} {cy}A{R} {r} 0 0 0 {cx + R} {cy}" stroke="{RED}" stroke-width="3"/>')
out.append(arrow(cx - 8, cy + r, cx + 12, cy + r, RED, 3, 12))
out.append(arrow(cx, cy, cx, cy - 46, INK, 2, 8))
out.append(text(cx + 8, cy - 34, "n", anchor="start", size=13))
out.append(arrow(cx + 72, cy - 80, cx + 101, cy - 114, BLUE, 2, 8))
out.append(text(cx + 107, cy - 112, "n", BLUE, "start", 13))
out.append(text(cx - 50, cy + 5, f'disc S₁', size=12))
out.append(text(cx - 112, cy - 84, f'dome S₂', BLUE, size=12))
out.append(text(cx, cy + r + 24, f'common rim C', RED))
out.append(text(cx, 18, "(b) one rim, two surfaces", size=13))
out.append(text(cx, 262, "same flux of the curl through both"))
write(out, 660, 274)
