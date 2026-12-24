"""A point charge above a grounded conducting plane and its image charge.

The charge +q sits at height d above the plane z = 0. Above the plane the field is that of
+q together with an image charge -q at depth d: field lines (solid) are traced from +q by
small steps along E until they reach the plane, where they meet it at right angles.
Below the plane the image field (dashed, lighter) is only a calculating device; the real
field there is zero. Lengths are in units of d; the drawing is a slice through the axis.
Used by content/electromagnetism/boundary-value-problems/uniqueness-theorems.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/boundary-value-problems/image-charge-plane.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 600, 380
SCALE = 70                       # pixels per unit d
CX, CY = 300, 190                # pixel position of the plane at x = 0
N_LINES = 14


def px(x, z):
    return CX + SCALE * x, CY - SCALE * z


def field(x, z):
    """Field of +q at (0, 1) and -q at (0, -1), arbitrary units."""
    ex = ez = 0.0
    for q, z0 in ((1, 1.0), (-1, -1.0)):
        dx, dz = x, z - z0
        r3 = (dx * dx + dz * dz) ** 1.5
        ex += q * dx / r3
        ez += q * dz / r3
    return ex, ez


def trace(angle, sign_z):
    """Trace a line from the charge at (0, sign_z) until it reaches z = 0 or leaves the box."""
    x, z = 0.08 * math.cos(angle), sign_z + 0.08 * math.sin(angle)
    pts = [(x, z)]
    for _ in range(3000):
        ex, ez = field(x, sign_z * z)
        ez *= sign_z
        n = math.hypot(ex, ez)
        h = 0.01
        x2, z2 = x + h * ex / n, z + h * ez / n
        if z2 * sign_z <= 0:
            t = z / (z - z2)
            pts.append((x + t * (x2 - x), 0.0))
            break
        x, z = x2, z2
        pts.append((x, z))
        if abs(x) > 4.1 or abs(z) > 2.6:
            break
    return pts


def poly(pts, colour, width, dash="", opacity=1.0):
    s = " ".join("{:.0f},{:.0f}".format(*px(x, z)) for x, z in pts[::5] + [pts[-1]])
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{s}" fill="none" stroke="{colour}" stroke-width="{width}" '
            f'stroke-opacity="{opacity}"{d}/>')


def text(x, y, s, colour=INK, size=12, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" text-anchor="{anchor}">{s}</text>'


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
# Conductor region below the plane.
parts.append(f'<rect x="10" y="{CY}" width="{W - 20}" height="{H - CY - 10}" fill="{OCHRE}" fill-opacity="0.10"/>')
for k in range(N_LINES):
    a = 2 * math.pi * (k + 0.5) / N_LINES
    real = trace(a, 1)
    parts.append(poly(real, RED, 1.5))
    image = [(x, -z) for x, z in real]
    parts.append(poly(image, BLUE, 1.2, "5 3", 0.6))
parts.append(f'<line x1="10" y1="{CY}" x2="{W - 10}" y2="{CY}" stroke="{INK}" stroke-width="2.5"/>')
qx, qy = px(0, 1)
ix, iy = px(0, -1)
parts += [f'<circle cx="{qx}" cy="{qy}" r="9" fill="{RED}"/>',
          text(qx, qy + 4, "+", "#ffffff", 14),
          f'<circle cx="{ix}" cy="{iy}" r="9" fill="#ffffff" stroke="{BLUE}" stroke-width="2" stroke-dasharray="3 2"/>',
          text(ix, iy + 4, "−", BLUE, 14),
          text(qx + 14, qy - 26, "charge +q", RED, 12, "start"),
          text(ix + 14, iy + 30, "image charge −q (not real)", BLUE, 12, "start"),
          text(W - 16, CY - 8, "grounded plane, V = 0", INK, 12, "end"),
          text(W - 16, CY + 18, "inside the conductor: real field is zero", INK, 11, "end"),
          f'<line x1="{qx - 40}" y1="{qy}" x2="{qx - 40}" y2="{CY}" stroke="{INK}" stroke-width="1"/>',
          text(qx - 46, (qy + CY) / 2 + 4, "d", INK, 13, "end")]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
