"""A sound pulse and the stiffness that sets its speed.

Left: a piston moves a short way to the right and stops. The displacement of the parcel at x is the
displacement of the piston at the earlier time t - x/c (exact in linear theory); thin lines are
parcels that were equally spaced. Right: pressure against density for air compressed without
exchange of heat (p proportional to rho^1.4) and at constant temperature (p proportional to rho);
the slope at the equilibrium point is c^2.
Used by content/fluid-dynamics/ideal-fluids/sound-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/ideal-fluids/sound-pulse-and-stiffness.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(pts, color=INK, w=1.5, dash=""):
    """Open polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}/>'


def area(pts, color, opacity=0.2, stroke="none"):
    """Filled polygon."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="1.5"/>'


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Arrow from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    head = [(x1, y1), (bx - 3.5 * uy, by + 3.5 * ux), (bx + 3.5 * uy, by - 3.5 * ux)]
    return line([(x0, y0), (bx, by)], color, w, dash) + area(head, color, 1)


def write(parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")


W, H = 660, 320
X0, L = 34, 330             # rest position of the piston and length of the tube, pixels
STEP, RISE = 13.0, 62.0     # piston displacement and distance travelled by sound while it moves


def piston(s):
    """Displacement of the piston when sound could have travelled a distance s since the start."""
    u = min(max(s / RISE, 0), 1)
    return STEP * (u - sin(2 * pi * u) / (2 * pi))


out = [text(195, 20, "A piston sends a pulse down a tube"), text(560, 20, "Stiffness of air")]
MARK = 17
for row, s in enumerate((0, 90, 170, 250)):
    y = 42 + 62 * row
    out.append(line([(X0 - 12, y), (X0 + L, y)], INK, 1.2) + line([(X0 - 12, y + 40), (X0 + L, y + 40)], INK, 1.2))
    d = ""
    for i in range(1, 41):
        x = 8.0 * i
        xs = X0 + x + piston(s - x)
        if i == MARK:
            out.append(line([(xs, y + 1), (xs, y + 39)], RED, 3.4))
        else:
            d += f"M{xs:.1f} {y + 2}v36"
    out.append(f'<path d="{d}" stroke="{BLUE}" stroke-width="1.3"/>')
    xp = X0 + piston(s)
    out.append(area([(xp - 9, y), (xp, y), (xp, y + 40), (xp - 9, y + 40)], INK, 0.75))
    if s:
        a, b = X0 + s - RISE, X0 + s
        out.append(line([(a, y + 44), (a, y + 49), (b, y + 49), (b, y + 44)], GREEN, 1.8))
x = X0 + 8 * MARK
out.append(line([(x, 36), (x, 286)], RED, 1, "3 4"))
out.append(text(200, 308, "green bracket: the pulse, moving at speed c", GREEN))

PX0, PX1, T, B = 450, 640, 45, 250


def q(r, p):
    return PX0 + (PX1 - PX0) * (r - 0.7) / 0.6, B - (B - T) * (p - 0.5) / 1.0


out.append(line([(PX0, T), (PX0, B), (PX1, B)], INK, 1.2))
rs = [0.7 + 0.03 * i for i in range(21)]
out.append(line([q(r, r ** 1.4) for r in rs], RED, 2.4) + line([q(r, r) for r in rs], BLUE, 2.2, "7 4"))
cx, cy = q(1, 1)
out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4" fill="{INK}"/>')
out.append(text(*q(1.12, 1.3), "no heat flow", RED, "end") + text(PX1, q(1, 0.86)[1], "constant T", BLUE, "end"))
for r in (0.8, 1.0, 1.2):
    x, _ = q(r, 1)
    out.append(line([(x, B), (x, B + 4)], INK, 1.2) + text(x, B + 18, f"{r:g}"))
for p in (0.6, 0.8, 1.0, 1.2, 1.4):
    _, y = q(1, p)
    out.append(line([(PX0 - 4, y), (PX0, y)], INK, 1.2) + text(PX0 - 8, y + 5, f"{p:g}", anchor="end"))
out.append(text(545, 290, "density ρ / ρ₀"))
out.append('<text transform="translate(410 148) rotate(-90)" text-anchor="middle" font-size="13">pressure p / p₀</text>')
write(out)
