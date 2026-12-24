"""Entanglement measures for two families of two-qubit states.

Left: entanglement entropy E, concurrence C and negativity N of cos(theta)|00> + sin(theta)|11>.
Right: entanglement of formation E_F, C and N of the Werner state, a fraction w of the Bell state
mixed with a fraction 1 - w of white noise.
Used by content/quantum-mechanics/quantum-information-and-computation/entanglement-measures.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/entanglement-measures-curves.py
"""
from math import atan2, degrees, log2, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color, dash="", width=2):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def dot(x, y, color):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>')


def axes(x0, x1, y0, y1, xticks, yticks, fx, fy):
    """Frame of a plot: x0..x1 and y0 (bottom)..y1 (top) in pixels, with labelled ticks."""
    path(f"M{x0} {y1}V{y0}H{x1}")
    for v in xticks:
        path(f"M{fx(v):.1f} {y0}v4")
        text(fx(v), y0 + 17, f"{v:g}")
    for v in yticks:
        path(f"M{x0} {fy(v):.1f}h-4")
        text(x0 - 7, fy(v) + 4, f"{v:g}", "end")


def sub(s):
    """Subscript, returning to the baseline afterwards."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def save():
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")


def formation(c):
    """Entanglement of formation in bits of a two-qubit state of concurrence c."""
    root = sqrt(max(0, 1 - c * c))
    return sum(-p * log2(p) for p in ((1 + root) / 2, (1 - root) / 2) if p > 0)


def pure(deg):
    return abs(sin(radians(2 * deg)))


def werner(w):
    return max(0, (3 * w - 1) / 2)


def fy(v):
    return 262 - v / 1.12 * 226


def left(deg):
    return 52 + deg / 90 * 260


def right(w):
    return 398 + w * 260


STYLES = ((formation, RED, ""), (lambda c: c, BLUE, "8 4"), (lambda c: c / 2, GREEN, "2 3"))
axes(52, 312, 262, 36, (0, 15, 30, 45, 60, 75, 90), (0, 0.5, 1), left, fy)
axes(398, 658, 262, 36, (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.5, 1), right, fy)
xs = [0, 0.4, 1, 2, 3, 4] + list(range(6, 85, 3)) + [86, 87, 88, 89, 89.6, 90]
ws = [0, 1 / 3] + [0.34 + 0.02 * i for i in range(33)] + [0.99, 1]
for f, color, dash in STYLES:
    curve([(left(x), fy(f(pure(x)))) for x in xs], color, dash)
    curve([(right(w), fy(f(werner(w)))) for w in ws], color, dash)
example = degrees(atan2(0.6, 0.8))
path(f"M{left(example):.1f} 262V36", INK, 1, "1 4")
path(f"M{right(0.8):.1f} 262V36M{right(1 / 3):.1f} 262V170", INK, 1, "1 4")
for f, color, _ in STYLES:
    dot(left(example), fy(f(pure(example))), color)
    dot(right(0.8), fy(f(werner(0.8))), color)
text(left(45), 20, "pure states")
text(right(0.5), 20, "Werner states")
for y, name, (_, color, dash) in zip((196, 214, 232), ("E", "C", "N"), STYLES):
    path(f"M{left(40)} {y - 4}h26", color, 2, dash)
    text(left(40) + 32, y, name, "start", color)
text(right(1 / 3), 163, "w = 1/3")
text(right(0.8) - 9, fy(0.70) - 2, "C", "end", BLUE)
text(right(0.8) + 9, fy(0.592) + 10, f'E{sub("F")}', "start", RED)
text(right(0.8) + 9, fy(0.35) + 12, "N", "start", GREEN)
text(right(0.1), fy(0) - 8, "separable", "start")
text(left(45), 300, "angle θ (degrees)")
text(right(0.5), 300, "Bell-state fraction w")
vtext(16, 149, "value of the measure")
save()
