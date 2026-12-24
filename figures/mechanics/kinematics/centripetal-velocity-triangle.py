"""The geometric argument for the centripetal acceleration v^2/r.

Left: two positions on the circle separated by an angle. Right: the two velocities drawn from
one point; they form a triangle similar to the one made by the two radii.
Used by content/mechanics/kinematics/uniform-circular-motion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/centripetal-velocity-triangle.py
"""
from math import cos, hypot, radians, sin
from pathlib import Path
from re import sub as sub_tags

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def line(points, color=INK, width=1.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x, y, dx, dy, color, width=2.0, dash=""):
    """Arrow from the pixel (x, y) by (dx, dy), with a filled head."""
    n = hypot(dx, dy)
    ux, uy = dx / n, dy / n
    tx, ty = x + dx, y + dy
    bx, by = tx - 9 * ux, ty - 9 * uy
    line([(x, y), (bx, by)], color, width, dash)
    out.append(f'<polygon points="{tx:.1f},{ty:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
               f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def text(x, y, s, anchor="start", color=INK, size=12):
    if "<tspan" in s and anchor != "start":     # some renderers anchor each tspan separately
        width = 0.6 * size * len(sub_tags("<[^>]*>", "", s))
        x, anchor = x - (width / 2 if anchor == "middle" else width), "start"
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, rest=""):
    """Subscript, then the rest of the label back on the baseline."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">{rest}</tspan>'


CX, CY, R = 165, 170, 110       # circle
A1, A2 = radians(25), radians(70)
VL = 92                         # length of the velocity arrows on the circle
text(CX, 18, "positions", "middle")
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}"/>')
pts = []
for a, dash, name in ((A1, "", "1"), (A2, "6 3", "2")):
    x, y = CX + R * cos(a), CY - R * sin(a)
    pts.append((x, y))
    line([(CX, CY), (x, y)], INK, 1.4)
    arrow(x, y, -VL * sin(a), -VL * cos(a), BLUE, 2, dash)
line(pts, RED, 2)


def wedge(x, y, rad, a, b):
    line([(x + rad * cos(a + (b - a) * i / 8), y - rad * sin(a + (b - a) * i / 8)) for i in range(9)])


wedge(CX, CY, 32, A1, A2)
mid = (A1 + A2) / 2
text(CX + 47 * cos(mid), CY - 47 * sin(mid) + 4, "Δθ", "middle")
dot(CX, CY, INK, 3)
for x, y in pts:
    dot(x, y)
text(CX + 62, CY - 14, it("r"), "middle")
text(CX + 16, CY - 66, it("r"), "middle")
text(CX + R * cos(mid) - 21, CY - R * sin(mid) + 16, "Δ" + it("r"), "middle", RED)
text(pts[0][0] - 24, pts[0][1] - VL * cos(A1) + 4, it("v") + sub("1"), "end", BLUE)
out.pop()
text(pts[0][0] - 30, pts[0][1] - 88, it("v") + sub("1"), "start", BLUE)
text(pts[1][0] - VL * sin(A2) - 4, pts[1][1] - VL * cos(A2) - 7, it("v") + sub("2"), "end", BLUE)

QX, QY, VR = 575, 270, 190      # velocity triangle
text(480, 18, "velocities from one point", "middle")
tips = []
for a, dash, name in ((A1, "", "1"), (A2, "6 3", "2")):
    dx, dy = -VR * sin(a), -VR * cos(a)
    arrow(QX, QY, dx, dy, BLUE, 2.2, dash)
    tips.append((QX + dx, QY + dy))
arrow(*tips[0], tips[1][0] - tips[0][0], tips[1][1] - tips[0][1], RED, 2.4)
wedge(QX, QY, 48, radians(90) + A1, radians(90) + A2)
m2 = radians(90) + mid
text(QX + 66 * cos(m2), QY - 66 * sin(m2) + 4, "Δθ", "middle")
dot(QX, QY)
text(QX - VR * 0.55 * sin(A1) + 8, QY - VR * 0.55 * cos(A1), it("v") + sub("1", f", length {it('v')}"), "start", BLUE)
text(QX - VR * 0.62 * sin(A2), QY - VR * 0.62 * cos(A2) + 20, it("v") + sub("2", f", length {it('v')}"), "end", BLUE)
mx, my = (tips[0][0] + tips[1][0]) / 2, (tips[0][1] + tips[1][1]) / 2
text(mx - 8, my - 6, "Δ" + it("v"), "end", RED)
text(330, 302, f"similar triangles: |Δ{it('v')}| / {it('v')} = |Δ{it('r')}| / {it('r')}", "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
