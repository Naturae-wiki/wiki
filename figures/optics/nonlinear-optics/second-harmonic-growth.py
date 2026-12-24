"""Growth of the second harmonic along a crystal.

Left: second-harmonic intensity against distance in units of the coherence length, for a weakly
converted fundamental. Phase matched: a parabola. Mismatched: sin^2, back to zero every two coherence
lengths. Right: with phase matching and depletion, the fraction of the power at each frequency against
the distance in units of the conversion length: tanh^2 and 1 - tanh^2.
Used by content/optics/nonlinear-optics/second-harmonic-generation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/nonlinear-optics/second-harmonic-growth.py
"""
from math import pi, sin, tanh
from pathlib import Path

INK, RED, GREEN = "#2b2724", "#8C3B2E", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 300
Y0, Y1 = 236, 44                       # rows of the bottom and top of both plots


def poly(pts, style):
    return ('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
            + f'" fill="none" {style}/>')


def axes(x0, x1, xticks, sx):
    """Frame with ticks and tick labels below."""
    s = f'<path d="M{x0} {Y1 - 12}V{Y0}H{x1}' + "".join(f"M{x0 + sx * t:.1f} {Y0}v5" for t in xticks)
    s += f'" fill="none" stroke="{INK}"/>'
    return s + "".join(f'<text x="{x0 + sx * t:.1f}" y="{Y0 + 20}" text-anchor="middle">{t}</text>'
                       for t in xticks)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: |A2|^2 in units of its first maximum with mismatch; matched: (pi u / 2)^2 ---
A, SX, TOP = 40, 42, 11.0


def row(v):
    return Y0 - v / TOP * (Y0 - Y1)


out.append(axes(A, A + 6 * SX + 10, range(7), SX))
us = [i / 20 for i in range(121)]
out.append(poly([(A + SX * u, row((pi * u / 2) ** 2)) for u in us if (pi * u / 2) ** 2 < TOP],
                f'stroke="{GREEN}" stroke-width="2.4"'))
out.append(poly([(A + SX * u, row(sin(pi * u / 2) ** 2)) for u in us],
                f'stroke="{RED}" stroke-width="2" stroke-dasharray="6 3"'))
out.append(f'<text x="{A + 2.25 * SX:.0f}" y="70" fill="{GREEN}">phase matched</text>'
           f'<text x="{A + 2.05 * SX:.0f}" y="{row(1.7):.0f}" fill="{RED}">not phase matched</text>'
           f'<text x="{A - 14}" y="20">second-harmonic intensity</text>'
           f'<text x="{A + 3 * SX}" y="{H - 18}" text-anchor="middle">distance / coherence length</text>')

# --- Right: depletion ---
B, SB = 400, 78
out.append(axes(B, B + 3 * SB + 8, range(4), SB))
for v in (0, 0.5, 1):
    y = Y0 - v * (Y0 - Y1)
    out.append(f'<path d="M{B} {y}h-5" stroke="{INK}"/><text x="{B - 9}" y="{y + 5}" text-anchor="end">{v:g}</text>')
xs = [i / 20 for i in range(61)]
out.append(poly([(B + SB * x, Y0 - tanh(x) ** 2 * (Y0 - Y1)) for x in xs], f'stroke="{GREEN}" stroke-width="2.4"'))
out.append(poly([(B + SB * x, Y0 - (1 - tanh(x) ** 2) * (Y0 - Y1)) for x in xs],
                f'stroke="{RED}" stroke-width="2" stroke-dasharray="6 3"'))
out.append(f'<text x="{B + 1.5 * SB:.0f}" y="92" fill="{GREEN}">second harmonic</text>'
           f'<text x="{B + 1.5 * SB:.0f}" y="190" fill="{RED}">fundamental</text>'
           f'<text x="{B - 22}" y="20">fraction of the power</text>'
           f'<text x="{B + 1.5 * SB}" y="{H - 18}" text-anchor="middle">distance / conversion length</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
