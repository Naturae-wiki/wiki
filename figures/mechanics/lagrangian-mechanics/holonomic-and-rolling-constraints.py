"""Left: a bead on a hoop, a holonomic constraint: one angle fixes its position.
Centre and right: a coin of radius R rolls without slipping round two closed loops, of radius
1.25 R and 1.5 R, seen from above. It returns to the same contact point and heading, but it has
turned by 1.25 and 1.5 turns, so the mark on its face ends in different places: no relation among
positions alone can express the rolling constraint.
Used by content/mechanics/lagrangian-mechanics/constraints.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/holonomic-and-rolling-constraints.py
"""
from math import cos, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, size=12):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
            f'font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.5, dash=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def arrow(x1, y1, x2, y2, color=INK, width=2, dash=""):
    """Straight arrow with a filled head at (x2, y2)."""
    n = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    head = (f"{x2:.1f},{y2:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} "
            f"{bx + 4 * uy:.1f},{by - 4 * ux:.1f}")
    return line([(x1, y1), (bx, by)], color, width, dash) + f'<polygon points="{head}" fill="{color}"/>'


def dot(x, y, r=4, color=INK, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>'


def write(parts, w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *parts, "</svg>"]) + "\n",
                                                  encoding="utf-8")


R = 42                      # coin radius in pixels
PX, PY = 300, 160           # contact point P
LOOPS = [("A", 1.25, BLUE, -1, ""), ("B", 1.5, RED, 1, "7 4")]

out = []
# --- Left: bead on a hoop ---
hx, hy, hr, ang = 92, 160, 62, radians(40)
bx, by = hx + hr * cos(ang), hy - hr * sin(ang)
out.append(f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="none" stroke="{INK}" stroke-width="2"/>')
out.append(line([(hx, hy), (hx + hr, hy)], INK, 1, "3 3"))
out.append(line([(hx, hy), (bx, by)], INK, 1))
out.append(line([(hx + 24 * cos(ang * i / 8), hy - 24 * sin(ang * i / 8)) for i in range(9)], INK, 1))
out.append(text(hx + 29, hy - 8, it("φ")))
out.append(dot(bx, by, 6, GREEN))
out.append(text(92, 22, "Holonomic", "middle", size=13))
out.append(text(92, 262, f'{it("x")}² + {it("y")}² = {it("R")}²', "middle"))
out.append(text(92, 280, "one coordinate is enough", "middle"))

# --- Centre: two loops of the contact point, from above ---
out.append(text(430, 22, "Non-holonomic: a coin rolling upright", "middle", size=13))
for name, ratio, color, side, dash in LOOPS:
    rho = ratio * R
    cy = PY + side * rho
    out.append(f'<circle cx="{PX}" cy="{cy:.1f}" r="{rho:.1f}" fill="none" stroke="{color}" '
               f'stroke-width="2"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    out.append(text(PX, cy - 2, f"loop {name}", "middle", color))
    out.append(text(PX, cy + 14, f'radius {ratio:g} {it("R")}', "middle", color))
    # direction of travel at the far side of the loop (heading reversed there)
    out.append(arrow(PX + 9, PY + side * 2 * rho, PX - 5, PY + side * 2 * rho, color))
out.append(arrow(PX - 20, PY, PX + 32, PY, INK, 3))
out.append(dot(PX, PY, 4))
out.append(text(PX - 40, PY + 3, it("P"), "end"))

# --- Right: face of the coin, seen from the right of its direction of travel ---
faces = [("start", 0.0, INK, 88)] + [(f"after {n}: {r:g} turns", r, c, y)
                                     for (n, r, c, _, _), y in zip(LOOPS, (178, 268))]
r = 27
for label, turns, color, y in faces:
    x = 450
    a = 2 * pi * turns      # clockwise from the top
    mx, my = x + r * sin(a), y - 22 - r * cos(a)
    out.append(f'<circle cx="{x}" cy="{y - 22}" r="{r}" fill="none" stroke="{color}" stroke-width="2"/>')
    out.append(line([(x, y - 22), (mx, my)], color, 2))
    out.append(dot(mx, my, 5, color))
    out.append(line([(x - 36, y + 5), (x + 36, y + 5)], INK, 1))
    out.append(text(x + 48, y - 18, label, color=color))
out.append(text(498, 88, "coin seen from the side"))
write(out, 660, 300)
