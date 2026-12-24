"""Two vector potentials for the same uniform magnetic field, pointing out of the page.

Left: Landau gauge A = B(0, x). Right: symmetric gauge A = (B/2)(-y, x). Arrows are to one common
scale. The dashed square has side 2 (arbitrary length unit) in both plots; the circulation of A
around it, computed numerically here, equals B times its area in both gauges.
Used by content/quantum-mechanics/three-dimensional-problems/charged-particle-in-magnetic-field.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/three-dimensional-problems/two-gauges-for-a-uniform-field.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
S, LEN = 50, 21             # pixels per length unit, and per unit of |A| / (B * unit)
CY = 172
GAUGES = [("Landau gauge", 165, RED, lambda x, y: (0.0, x)),
          ("symmetric gauge", 495, BLUE, lambda x, y: (-y / 2, x / 2))]


def circulation(a, c=(0.0, 0.0), h=1.0, n=200):
    """Line integral of a around the square of half side h centred at c, counterclockwise."""
    p = [(-h, -h), (h, -h), (h, h), (-h, h), (-h, -h)]
    tot = 0.0
    for (x0, y0), (x1, y1) in zip(p, p[1:]):
        for i in range(n):
            t = (i + 0.5) / n
            ax, ay = a(c[0] + x0 + t * (x1 - x0), c[1] + y0 + t * (y1 - y0))
            tot += (ax * (x1 - x0) + ay * (y1 - y0)) / n
    return tot


def arrow(x, y, dx, dy):
    """Arrow centred on (x, y) with pixel components dx, dy."""
    n = hypot(dx, dy)
    ux, uy = dx / n, dy / n
    a, b = x + dx / 2, y + dy / 2
    return (f"M{x - dx / 2:.1f} {y - dy / 2:.1f}L{a:.1f} {b:.1f}"
            f"M{a - 6 * ux + 3 * uy:.1f} {b - 6 * uy - 3 * ux:.1f}L{a:.1f} {b:.1f}"
            f"L{a - 6 * ux - 3 * uy:.1f} {b - 6 * uy + 3 * ux:.1f}")


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
for name, cx, color, a in GAUGES:
    assert abs(circulation(a) - 4) < 1e-9 and abs(circulation(a, (0.7, -0.4)) - 4) < 1e-9
    d, dots = "", ""
    for i in range(-2, 3):
        for j in range(-2, 3):
            ax, ay = a(i, j)
            if hypot(ax, ay) > 0:
                d += arrow(cx + S * i, CY - S * j, LEN * ax, -LEN * ay)
            else:
                dots += f'<circle cx="{cx + S * i}" cy="{CY - S * j}" r="2.5" fill="{color}"/>'
    out.append(f'<g fill="none"><path d="M{cx - 135} {CY}h270M{cx} {CY + 130}v-260" stroke="{INK}" '
               f'stroke-width="0.6"/><path d="M{cx - S} {CY - S}h{2 * S}v{2 * S}h{-2 * S}z" stroke="{INK}" '
               f'stroke-width="1.5" stroke-dasharray="6 4"/><path d="{d}" stroke="{color}" stroke-width="1.8"/></g>')
    out.append(dots)
    out.append(f'<text x="{cx + 138}" y="{CY + 4}">x</text>'
               f'<text x="{cx + 6}" y="{CY - 124}">y</text>')
out.append('<g text-anchor="middle">')
out.append(f'<text x="165" y="18">Landau gauge: A = B (0, x)</text>')
out.append(f'<text x="495" y="18">symmetric gauge: A = ½ B (−y, x)</text>')
out.append(f'<text x="330" y="322">circulation around each dashed square = B × (area), in both gauges</text>')
out.append(f'</g><g><circle cx="330" cy="60" r="8" fill="none" stroke="{INK}"/><circle cx="330" cy="60" r="2.5"/>'
           f'<text x="330" y="86" text-anchor="middle">B</text></g></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
