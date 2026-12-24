"""The particles of a medium while a pulse passes, at three equally spaced times.

Left: transverse displacement. Right: longitudinal displacement of the same size and shape.
The marked particle leaves its rest position (dashed line) and comes back; the pulse moves on.
Used by content/mechanics/mechanical-waves/wave-motion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/mechanical-waves/pulse-particles.py
"""
from math import exp, hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 290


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

N, GAP, AMP, WID = 25, 12.0, 20.0, 30.0     # particles, rest spacing, height and width of the pulse (px)
MARK = 12                                   # index of the marked particle
CENTRES = (MARK * GAP - 72, MARK * GAP, MARK * GAP + 72)   # pulse centre at the three times
ROWS = (92, 164, 236)


def pulse(x):
    return AMP * exp(-(x / WID) ** 2)


for x0, title, transverse in ((44, "transverse", True), (354, "longitudinal", False)):
    out.append(text(x0 + MARK * GAP, 16, title))
    xm = x0 + MARK * GAP
    out.append(line([(xm, 50), (xm, 262)], RED, 1, "5 3"))
    out.append(text(xm, 280, "rest position of the marked particle", color=RED))
    for row, (yb, c) in enumerate(zip(ROWS, CENTRES)):
        for i in range(N):
            d = pulse(i * GAP - c)
            x, y = (x0 + i * GAP, yb - d) if transverse else (x0 + i * GAP + d, yb)
            if i == MARK:
                out.append(f'<rect x="{x - 5:.1f}" y="{y - 5:.1f}" width="10" height="10" fill="{RED}"/>')
            else:
                out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{BLUE}"/>')
        yt = yb - 33
        if row == 0:
            out.append(arrow(x0 + c - 14, yt, x0 + c + 24, yt))
            out.append(text(x0 + c + 30, yt + 4, it("v"), "start"))
        if transverse:
            label = (it("t") + " = 0", it("τ"), "2" + it("τ"))[row]
            out.append(text(x0 - 10, yb + 4, label, "end"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
