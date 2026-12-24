"""Where the tidal field comes from.

Left: the pull of the Moon at the centre of the Earth and at eight points of its surface. Right:
the same pulls after subtracting the pull at the centre. The vectors are computed exactly, with
the Moon drawn as if it were only 5 Earth radii away so that the differences can be seen.
Used by content/mechanics/gravitation-and-central-forces/tides.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/tidal-difference.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    """Italic symbol with a subscript."""
    return (f'{it(s)}<tspan font-size="9" dy="3">{i}</tspan><tspan dy="-3">\u200b</tspan>')


def text(x, y, s, color=INK, anchor="start"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(pts, color=INK, width=2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 7 * ux, y1 - 7 * uy
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 3.5 * uy:.1f} {by + 3.5 * ux:.1f}'
               f'L{bx + 3.5 * uy:.1f} {by - 3.5 * ux:.1f}Z" fill="{color}"/>')


R, D = 74, 5.0                 # Earth radius in pixels, distance of the Moon in Earth radii
CY = 150


def pull(x, y):
    """Field of the Moon at (x, y), in units of its value at the centre."""
    r = hypot(D - x, y)
    return D * D * (D - x) / r ** 3, -D * D * y / r ** 3


points = [(cos(i * pi / 4), sin(i * pi / 4)) for i in range(8)]
for cx, diff, scale in ((120, False, 34), (452, True, 78)):
    out.append(f'<circle cx="{cx}" cy="{CY}" r="{R}" fill="#e3ebf0" stroke="{INK}"/>')
    if not diff:
        arrow(cx, CY, cx + scale, CY, BLUE, 3)
    out.append(f'<circle cx="{cx}" cy="{CY}" r="3" fill="{INK}"/>')
    for x, y in points:
        gx, gy = pull(x, y)
        if diff:
            gx -= 1
        x0, y0 = cx + R * x, CY - R * y
        arrow(x0, y0, x0 + scale * gx, y0 - scale * gy, RED if diff else BLUE, 2)
        out.append(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="2.5" fill="{INK}"/>')
text(120, 20, "pull of the Moon", INK, "middle")
text(452, 20, "pull minus the pull at the centre", INK, "middle")
text(299, CY - 14, "subtract", INK, "middle")
arrow(272, CY, 326, CY, INK, 2)
text(120, 262, "strongest on the near side,", INK, "middle")
text(120, 277, "weakest on the far side", INK, "middle")
text(452, 262, "outwards on both sides,", INK, "middle")
text(452, 277, "inwards above and below", INK, "middle")
arrow(590, CY, 650, CY, INK, 1.2)
text(620, CY - 10, "to the Moon", INK, "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
