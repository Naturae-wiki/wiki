"""A harmonic wave at five instants a quarter of a period apart.

The crest moves by one wavelength in one period, while the marked particle, at a fixed position,
goes once up and down.
Used by content/mechanics/mechanical-waves/harmonic-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/mechanical-waves/harmonic-wave-crest.py
"""
from math import cos, hypot, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 372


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

X0, LAM, AMP, NWAVE = 90, 200.0, 20.0, 2.6    # left edge, wavelength, amplitude (px), waves drawn
ROWS = [62 + 62 * j for j in range(5)]
XC = 0.25 * LAM                               # crest followed at t = 0
XP = 2 * LAM                                  # rest position of the marked particle


def y(x, turns):
    """Displacement (px) at x after a number of periods."""
    return AMP * cos(2 * pi * ((x - XC) / LAM - turns))


out.append(line([(X0 + XP, 36), (X0 + XP, ROWS[-1] + 26)], RED, 1, "2 3"))
out.append(line([(X0 + XC, ROWS[0] - AMP), (X0 + XC + LAM, ROWS[-1] - AMP)], GREEN, 1.5, "7 4"))
for j, yb in enumerate(ROWS):
    turns = j / 4
    out.append(line([(X0, yb), (X0 + NWAVE * LAM, yb)], INK, 0.5))
    pts = [i * NWAVE * LAM / 78 for i in range(79)]
    out.append(line([(X0 + x, yb - y(x, turns)) for x in pts], BLUE))
    xc = X0 + XC + turns * LAM
    out.append(f'<circle cx="{xc:.1f}" cy="{yb - AMP:.1f}" r="5" fill="{GREEN}"/>')
    out.append(f'<rect x="{X0 + XP - 5:.1f}" y="{yb - y(XP, turns) - 5:.1f}" width="10" height="10" fill="{RED}"/>')
    label = ["0", it("T") + "\u200a/4", it("T") + "\u200a/2", "3" + it("T") + "\u200a/4", it("T")][j]
    out.append(text(X0 - 10, yb + 4, (it("t") + " = " if j == 0 else "") + label, "end"))
yb = ROWS[-1] + 34
out.append(arrow(X0 + XC, yb, X0 + XC + LAM, yb, both=True, width=1.5))
out.append(text(X0 + XC + LAM / 2, yb + 18, "one wavelength " + it("λ") + " in one period " + it("T")))
out.append(text(X0 + XC, 26, "crest", color=GREEN))
out.append(text(X0 + XP, 26, "fixed position", color=RED))
out.append(arrow(X0 + 240, 22, X0 + 285, 22))
out.append(text(X0 + 232, 26, it("v"), "end"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
