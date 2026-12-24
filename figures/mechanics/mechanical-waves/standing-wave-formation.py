"""Two equal waves travelling in opposite directions and their sum, at five instants.

The travelling waves slide right and left by one eighth of a wavelength from row to row; the
sum keeps its nodes (circles) in place.
Used by content/mechanics/mechanical-waves/standing-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/mechanical-waves/standing-wave-formation.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 400


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="middle", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def line(pts, color=INK, width=2, dash=""):
    """Polyline through the points, given in pixels."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def arrow(x1, y1, x2, y2, color=INK, width=2, both=False):
    """Straight arrow in pixels, with a filled head (at both ends if asked)."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n

    def head(x, y, s):
        return (f'<polygon fill="{color}" points="{x:.1f},{y:.1f} '
                f'{x - s * 9 * ux - 4 * uy:.1f},{y - s * 9 * uy + 4 * ux:.1f} '
                f'{x - s * 9 * ux + 4 * uy:.1f},{y - s * 9 * uy - 4 * ux:.1f}"/>')
    a = 7 if both else 0
    out = line([(x1 + a * ux, y1 + a * uy), (x2 - 7 * ux, y2 - 7 * uy)], color, width) + head(x2, y2, 1)
    return out + (head(x1, y1, -1) if both else "")


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

X0, LAM, NW, UNIT = 76, 260.0, 2, 15.0     # left edge, wavelength (px), wavelengths drawn, px per A
ROWS = [80 + 66 * j for j in range(5)]
LABELS = ["0", it("T") + "\u200a/8", it("T") + "\u200a/4", "3" + it("T") + "\u200a/8", it("T") + "\u200a/2"]


def curve(y0, f, *style):
    n = 26 * NW
    return line([(X0 + LAM * NW * i / n, y0 - UNIT * f(2 * pi * NW * i / n)) for i in range(n + 1)], *style)


for k in range(2 * NW + 1):
    x = X0 + k * LAM / 2
    out.append(line([(x, 44), (x, ROWS[-1] + 30)], INK, 0.8, "2 4"))
for j, y0 in enumerate(ROWS):
    wt = pi * j / 4
    out.append(line([(X0, y0), (X0 + NW * LAM, y0)], INK, 0.5))
    out.append(curve(y0, lambda p: sin(p - wt), BLUE, 1.6, "7 4"))
    out.append(curve(y0, lambda p: sin(p + wt), OCHRE, 1.8, "2 3"))
    out.append(curve(y0, lambda p: 2 * sin(p) * cos(wt), RED, 2.6))
    for k in range(2 * NW + 1):
        out.append(f'<circle cx="{X0 + k * LAM / 2:.1f}" cy="{y0}" r="4" fill="{INK}"/>')
    out.append(text(X0 - 12, y0 + 4, (it("t") + " = " if j == 0 else "") + LABELS[j], "end"))
for x, color, w, dash, lab in ((90, BLUE, 1.6, "7 4", "moving right"), (235, OCHRE, 1.8, "2 3", "moving left"),
                               (375, RED, 2.6, "", "sum"), ):
    out.append(line([(x, 18), (x + 30, 18)], color, w, dash))
    out.append(text(x + 36, 22, lab, "start"))
out.append(f'<circle cx="475" cy="18" r="4" fill="{INK}"/>')
out.append(text(485, 22, "node", "start"))
yb = ROWS[-1] + 40
out.append(arrow(X0 + LAM / 2, yb, X0 + LAM, yb, both=True, width=1.4))
out.append(text(X0 + 0.75 * LAM, yb + 14, it("λ") + "/2"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
