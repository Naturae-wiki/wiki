"""Work done by each force on a crate pulled along a floor.

Left: the four forces on a 20 kg crate (rope 100 N at 30 degrees, friction 60 N, weight, normal
force), drawn to scale. Right: the work of each over a displacement of 5.0 m, and the net work.
Used by content/mechanics/work-and-energy/work.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/work-of-each-force.py
"""
from math import cos, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 270


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(d, color=INK, width=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def arrow(x0, y0, x1, y1, color=INK, width=2.0, extra="", size=8):
    """Straight arrow from (x0, y0) to (x1, y1), with a filled head."""
    length = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    bx, by = x1 - size * ux, y1 - size * uy
    half = 0.45 * size
    head = (f"{x1:.1f},{y1:.1f} {bx - half * uy:.1f},{by + half * ux:.1f} "
            f"{bx + half * uy:.1f},{by - half * ux:.1f}")
    return (line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width, extra)
            + f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
M, G, T, FRICTION, D, ANGLE = 20.0, 9.81, 100.0, 60.0, 5.0, radians(30)
NORMAL = M * G - T * sin(ANGLE)
PX = 0.5                                    # pixels per newton
CX, CY = 150, 135                           # centre of the crate
works = [("rope", T * D * cos(ANGLE), RED), ("friction", -FRICTION * D, BLUE),
         ("weight", 0.0, INK), ("normal", 0.0, INK)]
works.append(("net", sum(w for _, w, _ in works), GREEN))

# --- Left: the forces, to scale ---
out.append(line("M20 165H285", INK, 2))
out.append(f'<rect x="{CX - 36}" y="{CY - 30}" width="72" height="60" fill="#e8e0d6" stroke="{INK}"/>')
tip = (CX + 36 + T * PX * cos(ANGLE), CY - T * PX * sin(ANGLE))
out.append(line(f"M{CX + 36} {CY}h70", INK, 1, ' stroke-dasharray="3 3"'))
out.append(arrow(CX + 36, CY, *tip, RED, 2.5))
out.append(line(f"M{CX + 66} {CY}A30 30 0 0 0 {CX + 36 + 30 * cos(ANGLE):.1f} {CY - 30 * sin(ANGLE):.1f}"))
out.append(text(CX + 82, CY - 6, "30°"))
out.append(text(tip[0] + 14, tip[1] - 8, "rope 100 N", RED))
out.append(arrow(CX - 36, 158, CX - 36 - FRICTION * PX, 158, BLUE, 2.5))
out.append(text(CX - 42, 146, "friction 60 N", BLUE, "end"))
out.append(arrow(CX, CY, CX, CY + M * G * PX, INK, 2))
out.append(text(CX + 8, CY + M * G * PX, "weight 196 N", INK, "start"))
out.append(arrow(CX, CY - 30, CX, CY - 30 - NORMAL * PX, INK, 2))
out.append(text(CX - 8, CY - 24 - NORMAL * PX, "normal 146 N", INK, "end"))
out.append(arrow(30, 246, 280, 246, OCHRE, 2, ' stroke-dasharray="8 3"'))
out.append(text(155, 262, "displacement 5.0 m", OCHRE))

# --- Right: work of each force ---
Y0, SCALE = 150, 0.24                       # row of zero work, pixels per joule
out.append(line(f"M345 {Y0}H650"))
out.append(text(498, 20, "work over the 5.0 m, in joules"))
for i, (name, w, color) in enumerate(works):
    x = 378 + 60 * i
    if w:
        top = min(Y0, Y0 - w * SCALE)
        style = f'fill="{color}" fill-opacity="{0.75 if name == "net" else 0.3}" stroke="{color}"'
        out.append(f'<rect x="{x - 20}" y="{top:.1f}" width="40" height="{abs(w) * SCALE:.1f}" {style}/>')
    else:
        out.append(line(f"M{x - 20} {Y0}h40", color, 4))
    value = f"{w:+.0f}".replace("-", "−") if w else "0"
    out.append(text(x, Y0 - w * SCALE + (-6 if w >= 0 else 15), value, color))
    out.append(text(x, 255, name, color))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
