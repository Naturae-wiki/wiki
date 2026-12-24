"""Why derivatives of components are not enough: a uniform vector field in polar coordinates.

Left: the same vector V (thick arrows) at points on a circle, with the local polar directions
(thin dashed arrows), which turn from point to point. Right: the components V^r and r V^phi of that
constant vector against the angle, and the two terms of the covariant derivative along the circle,
the partial derivative of V^r and the Christoffel term, whose sum is zero.
Used by content/relativity/foundations-of-general-relativity/christoffel-symbols.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/foundations-of-general-relativity/uniform-field-polar-components.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

W, H = 660, 370
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def path(pts, color=INK, width=1.5, dash="", arrow=False, close=False, fill="none"):
    """Polyline through pixel points, optionally with an arrowhead at its end."""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    s = f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>'
    if arrow:
        (x0, y0), (x1, y1) = pts[-2:]
        n = hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        s += (f'<polygon points="{x1:.1f},{y1:.1f} {x1 - 9 * ux - 4 * uy:.1f},{y1 - 9 * uy + 4 * ux:.1f} '
              f'{x1 - 9 * ux + 4 * uy:.1f},{y1 - 9 * uy - 4 * ux:.1f}" fill="{color}"/>')
    return s


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def vtext(x, y, s):
    return f'<text transform="translate({x:.1f} {y:.1f}) rotate(-90)" text-anchor="middle">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

CX, CY, R, V = 150, 185, 88, 40          # left panel: centre, radius, length of the vector
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width="1"/>')
for k in range(8):
    f = k * pi / 4
    x, y = CX + R * cos(f), CY - R * sin(f)
    out.append(path([(x, y), (x + 30 * cos(f), y - 30 * sin(f))], RED, 1.4, "4 2", arrow=True))
    out.append(path([(x, y), (x - 30 * sin(f), y - 30 * cos(f))], BLUE, 1.4, "4 2", arrow=True))
    out.append(path([(x, y), (x + V, y)], INK, 3, arrow=True))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{INK}"/>')
out.append(path([(CX, CY), (CX + R * cos(pi / 4), CY - R * sin(pi / 4))], INK, 1))
out.append(path([(CX, CY), (CX + R, CY)], INK, 1))
out.append(path([(CX + 26 * cos(i * pi / 40), CY - 26 * sin(i * pi / 40)) for i in range(11)], INK, 1))
out.append(text(CX + 38, CY - 13, "φ"))
out.append(text(CX, 20, "one constant vector, turning axes"))
out.append(text(CX, 334, "thick: V; dashed: r and φ directions"))


def q(f, v):
    """Right panel: angle and value (in units of V) -> pixels."""
    return 372 + f / (2 * pi) * 260, 172 - v * 100


out.append(path([q(0, 1.15), q(0, -1.15)], INK, 1.2))
out.append(path([q(0, 0), q(2 * pi, 0)], INK, 1.2))
for v in (-1, 0, 1):
    out.append(path([(367, q(0, v)[1]), (372, q(0, v)[1])], INK, 1.2))
    out.append(text(362, q(0, v)[1] + 5, str(v).replace("-", "−"), anchor="end"))
for k in range(1, 5):
    x, y = q(k * pi / 2, 0)
    out.append(path([(x, y), (x, y + 5)], INK, 1.2))
    out.append(text(x, 303, f"{90 * k}°"))
fs = [i * 2 * pi / 48 for i in range(49)]
out.append(path([q(f, cos(f)) for f in fs], RED, 2.6))                     # V^r
out.append(path([q(f, -sin(f)) for f in fs], BLUE, 2, "7 4"))              # d V^r / d phi = r V^phi
out.append(path([q(f, sin(f)) for f in fs], GREEN, 2.2, "2 4"))            # Gamma^r_{phi phi} V^phi
out.append(text(502, 20, "its components along the circle"))
for i, (c, d, s) in enumerate(((RED, "", "component along r"), (BLUE, "7 4", "its partial derivative in φ"),
                               (GREEN, "2 4", "Christoffel term"))):
    y = 324 + 18 * i
    out.append(path([(400, y), (432, y)], c, 2.4, d))
    out.append(text(440, y + 5, s, anchor="start"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
