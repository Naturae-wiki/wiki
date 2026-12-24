"""Buoyancy as a difference of pressure, and the stability of floating blocks.

Left: pressure on the faces of a submerged cube, with arrows proportional to the pressure due to
the liquid. Middle and right: two floating blocks of relative density 0.5 tilted by 12 degrees, a
wide one and a tall one. The centre of buoyancy B is the centroid of the submerged polygon,
computed exactly; the vertical through it meets the axis of the block at M. If M is above the
centre of mass G, the weight and the buoyancy turn the block back upright.
Used by content/fluid-dynamics/fluid-statics/buoyancy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/fluid-statics/buoyancy-and-stability.py
"""
from math import cos, hypot, radians, sin
from pathlib import Path

W, H = 660, 330
SURF = 130                  # pixel row of the water surface
TILT = radians(12)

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


def dot(x, y, color=INK, r=4.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Arrow from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    head = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, w, dash) + area(head, color, 1)


def write(parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")




def clip(poly):
    """Part of the polygon below the water line y = 0 (y upwards)."""
    res = []
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if y0 <= 0:
            res.append((x0, y0))
        if (y0 <= 0) != (y1 <= 0):
            t = y0 / (y0 - y1)
            res.append((x0 + t * (x1 - x0), 0.0))
    return res


def centroid(poly):
    a = cx = cy = 0.0
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        k = x0 * y1 - x1 * y0
        a, cx, cy = a + k / 2, cx + (x0 + x1) * k / 6, cy + (y0 + y1) * k / 6
    return cx / a, cy / a


def block(x0, b, h, title, verdict):
    """Floating block of width b and height h (pixels). At relative density 1/2 its centre G
    stays on the water line at any tilt, by symmetry."""
    def rot(x, y):          # clockwise tilt about G
        return x * cos(TILT) + y * sin(TILT), -x * sin(TILT) + y * cos(TILT)

    corners = [rot(x, y) for x, y in ((-b / 2, -h / 2), (b / 2, -h / 2), (b / 2, h / 2), (-b / 2, h / 2))]
    wet = clip(corners)
    bx, by = centroid(wet)
    m = bx / sin(TILT)      # distance GM along the axis, positive above G
    mx, my = rot(0, m)

    def s(x, y):
        return x0 + x, SURF - y

    r = area([s(*c) for c in corners], OCHRE, 0.12, INK) + area([s(*c) for c in wet], BLUE, 0.22)
    r += line([s(*rot(0, -h / 2 - 8)), s(*rot(0, h / 2 + 12))], INK, 1, "5 3")
    r += arrow(*s(0, 0), *s(0, -92), RED, 2.4)
    r += arrow(*s(bx, by), *s(bx, by + 92), BLUE, 2.4)
    side = 1 if bx > 0 else -1
    r += dot(*s(0, 0), RED) + dot(*s(bx, by), BLUE) + dot(*s(mx, my), INK)
    r += text(*s(-9 * side, -14 if side > 0 else 6), "G", RED, "end" if side > 0 else "start")
    r += text(*s(bx + 9 * side, by - (8 if side > 0 else 14)), "B", BLUE, "start" if side > 0 else "end")
    r += text(*s(mx + (10 if side > 0 else -10), my - 4), "M", INK, "start" if side > 0 else "end")
    return r + text(x0, 22, title) + text(x0, 290, verdict)


out = [line([(10, SURF), (650, SURF)], BLUE, 1.5)]
out.append(f'<rect x="10" y="{SURF}" width="640" height="138" fill="{BLUE}" fill-opacity="0.08"/>')
# --- Left: submerged cube; arrow length = 0.42 px per px of depth ---
K, xl, xr, yt, yb = 0.42, 75, 135, 165, 225
out.append(area([(xl, yt), (xr, yt), (xr, yb), (xl, yb)], OCHRE, 0.25, INK))
for i in range(3):
    x = xl + 12 + i * (xr - xl - 24) / 2
    out.append(arrow(x, yt - K * (yt - SURF), x, yt, INK, 1.6))
    out.append(arrow(x, yb + K * (yb - SURF), x, yb, INK, 1.6))
    y = yt + 10 + i * (yb - yt - 20) / 2
    out.append(arrow(xl - K * (y - SURF), y, xl, y, INK, 1.6))
    out.append(arrow(xr + K * (y - SURF), y, xr, y, INK, 1.6))
out.append(text(105, 22, "Pressure on a cube"))
out.append(text(105, 290, "net push: upwards"))
out.append(block(315, 130, 65, "Wide block, tilted", "M above G: stable"))
out.append(block(540, 62, 105, "Tall block, tilted", "M below G: capsizes"))
out.append(text(330, 318, "G: centre of mass, weight down. B: centre of buoyancy, buoyant force up."))
write(out)
