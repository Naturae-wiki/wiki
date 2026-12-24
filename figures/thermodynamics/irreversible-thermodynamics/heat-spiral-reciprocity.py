"""What reciprocity forbids in heat conduction.

Steady flow from a hot line through a wide crystal plate. Left: symmetric conductivity tensor with
k1 = 3 k2 along tilted axes: isotherms are ellipses, heat flows in straight lines.
Right: a tensor with an antisymmetric part a = k: isotherms are circles, heat would spiral.
Used by content/thermodynamics/irreversible-thermodynamics/onsager-relations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/irreversible-thermodynamics/heat-spiral-reciprocity.py
"""
from math import cos, exp, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="start", color=INK, size=12, rot=None):
    """Text at a pixel position; rot turns it about that point."""
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{turn}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def dot(x, y, color=INK, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def head(x, y, dx, dy, color=INK, s=8):
    """Arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<polygon points="{x:.1f},{y:.1f} {x - a - b * .45:.1f},{y - b + a * .45:.1f} '
               f'{x - a + b * .45:.1f},{y - b - a * .45:.1f}" fill="{color}"/>')


def write(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
           f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")

CY, RMAX = 158, 112


def symmetric(cx, tilt=30, ratio=3.0):
    """Isotherms x^2/k1 + y^2/k2 = const in axes turned by tilt; radial flow lines."""
    out.append(f'<g transform="translate({cx} {CY}) rotate({-tilt})">')
    for s in (18, 32, 46, 60):
        out.append(f'<ellipse rx="{s * sqrt(ratio):.1f}" ry="{s}" fill="none" stroke="{BLUE}" '
                   f'stroke-width="1.4" stroke-dasharray="5 4"/>')
    out.append("</g>")
    for i in range(8):
        t = radians(-tilt + 45 * i)
        r = 1 / sqrt(cos(radians(45 * i)) ** 2 / ratio + sin(radians(45 * i)) ** 2) * 66
        x, y = cx + r * cos(t), CY + r * sin(t)
        path(f"M{cx} {CY}L{x - 6 * cos(t):.1f} {y - 6 * sin(t):.1f}", RED, 2)
        head(x, y, cos(t), sin(t), RED, 9)


def spiral(cx, ratio=1.0):
    """Circular isotherms; flow with a transverse part `ratio` times the radial one."""
    for s in (28, 50, 72, 94):
        out.append(f'<circle cx="{cx}" cy="{CY}" r="{s}" fill="none" stroke="{BLUE}" '
                   f'stroke-width="1.4" stroke-dasharray="5 4"/>')
    for i in range(8):
        pts = []
        for j in range(23):
            r = 6 * (RMAX / 6) ** (j / 22)
            t = radians(45 * i) + ratio * (j / 22) * 2.9258   # ln(112/6): dtheta = ratio dr/r
            pts.append((cx + r * cos(t), CY + r * sin(t)))
        curve(pts, RED, 2)
        # The tangent makes a fixed angle with the radius: (1, ratio) in (r, theta).
        head(*pts[-1], cos(t) - ratio * sin(t), sin(t) + ratio * cos(t), RED, 9)


symmetric(165)
spiral(490)
for cx in (165, 490):
    dot(cx, CY, INK, 5)
text(165, 22, "symmetric tensor: observed", "middle", size=13)
text(490, 22, "antisymmetric part: forbidden", "middle", size=13)
path("M150 306h32", RED, 2)
head(190, 306, 1, 0, RED, 9)
text(198, 310, "heat flow", color=RED)
path("M330 306h40", BLUE, 1.4, "5 4")
text(378, 310, "lines of equal temperature", color=BLUE)
write(660, 325)
