"""Population inversion: three-level and four-level pumping schemes, and the steady inversion they give.

Left: level diagrams. Right: (N_upper - N_lower)/N against W*tau, the pump rate per atom times the
lifetime of the upper laser level, for ideal schemes with equal degeneracies and no laser light.
Used by content/optics/lasers/population-inversion.md.
"""
import re
from math import atan2, cos, log10, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def line(pts, color=INK, w=1.6, dash="", fill="none", extra=""):
    """Polyline through pts, in pixels."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def text(x, y, s, anchor="middle", color=INK, extra=""):
    if "<tspan" in s and anchor != "start":     # place by estimated width: some renderers misplace tspans
        width = 7.7 * len(re.sub("<[^>]*>", "", s))
        x, anchor = x - width / (2 if anchor == "middle" else 1), "start"
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def head(a, b, color=INK, t=1.0, size=8):
    """Arrowhead on the segment a-b with its tip at the fraction t of the way."""
    x, y = a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
    g = atan2(b[1] - a[1], b[0] - a[0])
    q = [(x, y)] + [(x - size * cos(g + e), y - size * sin(g + e)) for e in (0.42, -0.42)]
    out.append('<polygon points="' + " ".join(f"{u:.1f},{v:.1f}" for u, v in q) + f'" fill="{color}"/>')


def save(width, height):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
           f'height="{height}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


W, H = 660, 350


def arrow(a, b, color, w=2.0, dash=""):
    line([a, b], color, w, dash)
    head(a, b, color, size=9)


def scheme(x, title, levels, laser):
    """Level diagram: levels = [(row, label)], from the bottom up; pump on the left, laser on the right."""
    text(x + 62, 24, title, extra=' font-weight="bold"')
    for y, lab in levels:
        line([(x, y), (x + 125, y)], INK, 2.2)
        text(x - 6, y + 5, lab, "end")
    bottom, top = levels[0][0], levels[-1][0]
    arrow((x + 25, bottom), (x + 25, top + 2), BLUE, 3)
    text(x + 18, (bottom + top) / 2 + 5, "pump", "middle", BLUE, f' transform="rotate(-90 {x + 18} {(bottom + top) / 2 + 5})"')
    up, low = laser
    arrow((x + 62, top), (x + 62, up - 2), INK, 1.4, "4 3")
    text(x + 70, (top + up) / 2 + 5, "fast", "start")
    arrow((x + 95, up), (x + 95, low - 2), RED, 3)
    text(x + 88, (up + low) / 2 + 5, "laser", "end", RED)


scheme(28, "three levels", [(290, "1"), (120, "2"), (60, "3")], (120, 290))
scheme(200, "four levels", [(290, "0"), (235, "1"), (120, "2"), (60, "3")], (120, 235))
arrow((262, 235), (262, 288), INK, 1.4, "4 3")
text(270, 267, "fast", "start")
text(90, 312, "ground level")
text(262, 312, "ground level")

# --- Right: inversion against x = W tau, logarithmic from 0.01 to 100 ---
X = lambda x: 410 + 235 * (log10(x) + 2) / 4
Y = lambda f: 165 - 115 * f
line([(X(0.01), Y(1.05)), (X(0.01), Y(-1.05)), (X(100), Y(-1.05))])
line([(X(0.01), Y(0)), (X(100), Y(0))], INK, 1, "2 3")
for x, s in ((0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")):
    line([(X(x), Y(-1.05)), (X(x), Y(-1.05) + 4)])
    text(X(x), Y(-1.05) + 19, s)
for f, s in ((1, "1"), (0.5, "0.5"), (0, "0"), (-0.5, "−0.5"), (-1, "−1")):
    line([(X(0.01) - 4, Y(f)), (X(0.01), Y(f))])
    text(X(0.01) - 8, Y(f) + 4.5, s, "end")
xs = [10 ** (-2 + i / 12) for i in range(49)]
line([(X(x), Y(x / (1 + x))) for x in xs], BLUE, 2.4)
line([(X(x), Y((x - 1) / (x + 1))) for x in xs], RED, 2.4, "7 4")
text(X(0.013), Y(0.3), "four levels", "start", BLUE)
text(X(5), Y(0.4), "three levels", "start", RED)
out.append(f'<circle cx="{X(1):.1f}" cy="{Y(0):.1f}" r="4" fill="{RED}"/>')
text(X(1) + 9, Y(0) + 18, "transparency", "start", RED)
text(X(0.01), 24, "inversion / number of atoms", "start")
text(X(1), 335, f'pump rate × lifetime, {it("Wτ")}')
save(W, H)
