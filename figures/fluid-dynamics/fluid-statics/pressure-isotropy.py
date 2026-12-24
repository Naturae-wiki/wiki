"""Pressure at a point acts equally in all directions.

Left: a small body at rest in a fluid; at every point of its surface the fluid pushes along the
inward normal, with the same strength all round when the body is small.
Right: the wedge used to prove it. Forces (per unit depth) on the three faces are p_x dz, p_z dx and
p_s ds, each normal to its face; the weight, proportional to the area of the wedge, vanishes
faster than the surface forces as the wedge shrinks, so p_x = p_z = p_s for any angle theta.
Used by content/fluid-dynamics/fluid-statics/pressure.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/fluid-statics/pressure-isotropy.py
"""
from math import atan2, cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 300
SUB = '<tspan baseline-shift="sub" font-size="10">{}</tspan>'


def arrow(x0, y0, x1, y1, color, width=2.0):
    """An arrow from (x0, y0) to (x1, y1), as a path with a filled head."""
    ang = atan2(y1 - y0, x1 - x0)
    hx, hy = x1 - 9 * cos(ang), y1 - 9 * sin(ang)
    left = (hx + 4 * sin(ang), hy - 4 * cos(ang))
    right = (hx - 4 * sin(ang), hy + 4 * cos(ang))
    return (f'<path d="M{x0:.1f} {y0:.1f}L{hx:.1f} {hy:.1f}" stroke="{color}" stroke-width="{width}"/>'
            f'<path d="M{x1:.1f} {y1:.1f}L{left[0]:.1f} {left[1]:.1f}L{right[0]:.1f} {right[1]:.1f}Z" '
            f'fill="{color}"/>')


def main():
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
    # Left panel: a small sphere with equal inward pressure arrows.
    cx, cy, r = 140, 150, 55
    svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    for k in range(12):
        a = 2 * pi * k / 12
        svg.append(arrow(cx + (r + 38) * cos(a), cy + (r + 38) * sin(a),
                         cx + (r + 2) * cos(a), cy + (r + 2) * sin(a), BLUE, 1.8))
    svg.append(f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" font-size="12">body at rest</text>')
    svg.append(f'<text x="{cx}" y="285" text-anchor="middle">same p in every direction</text>')
    # Right panel: the wedge, right angle at O, horizontal side dx, vertical side dz.
    ox, oy, dx, dz = 400, 240, 190, 140
    ax_, ay = ox + dx, oy          # end of the bottom face
    bx, by = ox, oy - dz           # top of the vertical face
    svg.append(f'<path d="M{ox} {oy}L{ax_} {ay}L{bx} {by}Z" fill="{BLUE}" fill-opacity="0.08" '
               f'stroke="{INK}" stroke-width="1.6"/>')
    svg.append(f'<path d="M{ox + 12} {oy}V{oy - 12}H{ox}" fill="none" stroke="{INK}"/>')
    # Angle theta at the bottom-right vertex, between the bottom face and the slanted face.
    theta = atan2(dz, dx)
    svg.append(f'<path d="M{ax_ - 38} {ay}A38 38 0 0 1 {ax_ - 38 * cos(theta):.1f} {ay - 38 * sin(theta):.1f}" '
               f'fill="none" stroke="{INK}"/>')
    svg.append(f'<text x="{ax_ - 58}" y="{ay - 8}" font-style="italic">θ</text>')
    # Surface forces, each pushing inward along the normal of its face, drawn at mid-face.
    svg.append(arrow(ox - 60, oy - dz / 2, ox - 3, oy - dz / 2, RED))
    svg.append(f'<text x="{ox - 62}" y="{oy - dz / 2 - 10}" font-style="italic">p{SUB.format("x")} dz</text>')
    svg.append(arrow(ox + dx / 2, oy + 50, ox + dx / 2, oy + 3, RED))
    svg.append(f'<text x="{ox + dx / 2 + 8}" y="{oy + 44}" font-style="italic">p{SUB.format("z")} dx</text>')
    mx, my = (ax_ + bx) / 2, (ay + by) / 2
    nx, ny = dz / hypot(dx, dz), -dx / hypot(dx, dz)   # outward normal of the slanted face (SVG y down)
    svg.append(arrow(mx + 60 * nx, my + 60 * ny, mx + 3 * nx, my + 3 * ny, RED))
    svg.append(f'<text x="{mx + 64 * nx + 4:.1f}" y="{my + 64 * ny:.1f}" font-style="italic">p{SUB.format("s")} ds</text>')
    # Weight from the centroid, dashed to set it apart from the surface forces.
    gx, gy = ox + dx / 3, oy - dz / 3
    svg.append(f'<path d="M{gx:.1f} {gy:.1f}V{gy + 30:.1f}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 3"/>'
               f'<path d="M{gx - 4:.1f} {gy + 28:.1f}L{gx:.1f} {gy + 37:.1f}L{gx + 4:.1f} {gy + 28:.1f}Z" fill="{INK}"/>')
    svg.append(f'<text x="{gx + 8:.1f}" y="{gy + 30:.1f}" font-size="12">weight</text>')
    svg.append(f'<text x="{ox + dx / 2}" y="22" text-anchor="middle" font-size="12">small fluid wedge</text>')
    svg.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()
