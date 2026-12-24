"""Wheel spinning up from rest at constant angular acceleration alpha.

Starting from rest omega^2 = 2 alpha theta, so in units of the constant tangential part alpha r
the radial part is 2 theta. Left: the acceleration at four angles. Right: the parts against theta.
Used by content/mechanics/kinematics/non-uniform-circular-motion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/nonuniform-spin-up.py
"""
from math import cos, hypot, sin
from pathlib import Path
from re import sub as sub_tags

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def line(points, color=INK, width=1.0, dash="", fill="none", close=False):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")
    path(d, color, width, dash, fill)


def arrow(x, y, dx, dy, color, width=2.0, dash=""):
    """Arrow from the pixel (x, y) by (dx, dy), with a filled head."""
    n = hypot(dx, dy)
    ux, uy = dx / n, dy / n
    tx, ty = x + dx, y + dy
    bx, by = tx - 9 * ux, ty - 9 * uy
    line([(x, y), (bx, by)], color, width, dash)
    out.append(f'<polygon points="{tx:.1f},{ty:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
               f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4.5, fill=None):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" '
               f'stroke="{color}"/>')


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


CX, CY, R, S = 165, 160, 108, 25.0     # centre, radius, pixels per unit alpha r

out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
line([(CX, CY), (CX + R, CY)], INK, 0.7, "2 3")
line([(CX - 4, CY), (CX + 4, CY)])
line([(CX, CY - 4), (CX, CY + 4)])
for theta, name in ((0.0, "0"), (0.5, "0.5"), (1.0, "1"), (2.0, "2 rad")):
    x, y = CX + R * cos(theta), CY - R * sin(theta)
    tx, ty = -sin(theta), -cos(theta)                # tangent, anticlockwise, in pixels
    nx, ny = -cos(theta), sin(theta)                 # towards the centre
    ar = 2 * theta
    if ar:
        arrow(x, y, S * ar * nx, S * ar * ny, RED)
        arrow(x, y, S * (ar * nx + tx), S * (ar * ny + ty), INK, 1.5)
        end = (x + S * (ar * nx + tx), y + S * (ar * ny + ty))
        line([(x + S * tx, y + S * ty), end, (x + S * ar * nx, y + S * ar * ny)], INK, 0.6, "2 3")
    arrow(x, y, S * tx, S * ty, BLUE, 2, "4 2")
    dot(x, y, r=3.5)
    text(x + 16 * cos(theta) + (4 if theta < 1.5 else -8), y - 16 * sin(theta) + 4, name, "middle")
text(CX, 290, "anticlockwise, from rest", "middle")
arrow(18, 20, 26, 0, BLUE, 2, "4 2")
text(50, 24, it("a") + sub("t"), color=BLUE)
arrow(80, 20, 26, 0, RED)
text(112, 24, it("a") + sub("r"), color=RED)
arrow(142, 20, 26, 0, INK, 1.5)
text(174, 24, "sum " + it("a"))

X0, X1, Y0, Y1, TMAX, AMAX = 385, 625, 245, 35, 2.0, 4.4


def px(t):
    return X0 + (X1 - X0) * t / TMAX


def py(a):
    return Y0 - (Y0 - Y1) * a / AMAX


line([(X0, Y1), (X0, Y0), (X1, Y0)])
for k in range(5):
    line([(px(k / 2), Y0), (px(k / 2), Y0 + 4)])
    text(px(k / 2), Y0 + 17, f"{k / 2:g}", "middle")
    line([(X0 - 4, py(k)), (X0, py(k))])
    text(X0 - 8, py(k) + 4, str(k), "end")
line([(px(0), py(1)), (px(2), py(1))], BLUE, 2, "6 4")
line([(px(0), py(0)), (px(2), py(4))], RED, 2)
line([(px(i / 20), py(hypot(1, i / 10))) for i in range(41)], INK, 1.5)
line([(px(0.5), py(1)), (px(0.5), Y0)], INK, 0.7, "2 3")
dot(px(0.5), py(1), r=3.5)
text(px(1.35), py(1) - 7, "tangential: 1", color=BLUE)
text(px(1.3) + 8, py(2.6) + 14, "radial: 2" + it("θ"), color=RED)
text(px(1.02), py(2.75), "magnitude", "end")
text((X0 + X1) / 2, Y0 + 38, f"angle turned {it('θ')} (rad)", "middle")
out.append(f'<text transform="translate(352 {(Y0 + Y1) / 2:.0f}) rotate(-90)" '
           f'text-anchor="middle">acceleration, in units of αr</text>')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
