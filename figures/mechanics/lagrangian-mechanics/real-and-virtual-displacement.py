"""Left: a block on a smooth wedge that is being pushed to the right. The virtual displacement
delta r lies along the slope with the wedge frozen, so it is perpendicular to the normal force N.
The real displacement dr also contains the motion of the wedge and is not perpendicular to N.
Right: the acceleration of the block along the slope, g sin(alpha) - A cos(alpha), for alpha = 30
degrees, against the acceleration A of the wedge.
Used by content/mechanics/lagrangian-mechanics/dalemberts-principle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/real-and-virtual-displacement.py
"""
from math import cos, radians, sin, sqrt, tan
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


G, ALPHA = 9.81, radians(30)
BASE, X0, LEN = 235, 40, 250        # base row, left end of the wedge, base length
SHIFT, STEP = 52, 80                # wedge displacement and slide along the slope, in pixels
HT = LEN * tan(ALPHA)


def slope(s, shift=0):
    """Point at distance s down the slope of the wedge displaced by shift."""
    return X0 + shift + s * cos(ALPHA), BASE - HT + s * sin(ALPHA)


out = [text(165, 22, "Real and virtual displacement", "middle", size=13)]
for sh, color, w, dash in ((SHIFT, "#8d857c", 1.2, "5 4"), (0, INK, 2, "")):
    out.append(line([(X0 + sh, BASE - HT), (X0 + sh, BASE), (X0 + LEN + sh, BASE), (X0 + sh, BASE - HT)],
                    color, w, dash))
s0 = 95
px, py = slope(s0)
qx, qy = slope(s0 + STEP)
rx, ry = slope(s0 + STEP, SHIFT)
out.append(line([(qx, qy), (rx, ry)], "#8d857c", 1.2, "2 3"))
out.append(arrow(px, py, qx, qy, BLUE, 2.5))
out.append(arrow(px, py, rx, ry, RED, 2.5, "7 4"))
out.append(arrow(px, py, px + 70 * sin(ALPHA), py - 70 * cos(ALPHA), GREEN, 2.5))
# right-angle mark between N and the slope
u, n = (cos(ALPHA), sin(ALPHA)), (sin(ALPHA), -cos(ALPHA))
out.append(line([(px + 10 * n[0], py + 10 * n[1]), (px + 10 * (n[0] + u[0]), py + 10 * (n[1] + u[1])),
                 (px + 10 * u[0], py + 10 * u[1])], INK, 1))
out.append(dot(px, py, 6))
out.append(text(px + 70 * sin(ALPHA) + 8, py - 62, f'{it("N")}', color=GREEN, size=14))
out.append(text((px + qx) / 2 - 8, (py + qy) / 2 + 20, f'δ{it("r")}', "end", BLUE, 14))
out.append(text((px + rx) / 2 + 14, (py + ry) / 2 - 8, f'd{it("r")}', "start", RED, 14))
bx = X0 + LEN
out.append(line([(bx - 38 * cos(ALPHA * i / 6), BASE - 38 * sin(ALPHA * i / 6)) for i in range(7)], INK, 1))
out.append(text(bx - 42, BASE - 8, it("α"), "end"))
out.append(text(X0 + SHIFT + 8, BASE - 8, "wedge at " + it("t")))
out.append(arrow(X0, BASE + 18, X0 + SHIFT, BASE + 18, INK, 1.5))
out.append(text(X0 + SHIFT + 8, BASE + 22, f'wedge moves in d{it("t")}'))

# --- Right: acceleration along the slope against A ---
QX, QW, Y5, Y0 = 430, 200, 60, 200  # pixel columns and rows of the plot


def gx(a):
    return QX + a / 8 * QW


def gy(q):
    return Y0 - q / 5 * (Y0 - Y5)


def qdd(a):
    return G * sin(ALPHA) - a * cos(ALPHA)


out.append(text(530, 22, "Acceleration along the slope", "middle", size=13))
out.append(line([(QX, 45), (QX, 262)], INK, 1) + line([(QX, Y0), (QX + QW, Y0)], INK, 1))
for a in (2, 4, 8):
    out.append(line([(gx(a), Y0), (gx(a), Y0 + 4)], INK, 1) + text(gx(a), Y0 + 17, a, "middle"))
for q in (-2, 0, 2, 4):
    out.append(line([(QX - 4, gy(q)), (QX, gy(q))], INK, 1)
               + text(QX - 8, gy(q) + 4, str(q).replace("-", "−"), "end"))
out.append(line([(gx(0), gy(qdd(0))), (gx(8), gy(qdd(8)))], BLUE, 2.5))
out.append(dot(gx(2), gy(qdd(2)), 5, RED) + text(gx(2) + 10, gy(qdd(2)) - 4, "worked example", color=RED))
a0 = G * tan(ALPHA)
out.append(f'<rect x="{gx(a0) - 5:.1f}" y="{Y0 - 5}" width="10" height="10" fill="{GREEN}"/>')
out.append(text(gx(a0) - 4, Y0 - 12, f'{it("A")} = {it("g")} tan {it("α")}', "start", GREEN))
out.append(text(gx(5.2), Y0 + 38, f'{it("A")} (m/s²)', "end"))
out.append(f'<text transform="translate(394 165) rotate(-90)" text-anchor="middle" font-size="12" '
           f'fill="{INK}">acceleration of {it("q")} (m/s²)</text>')
write(out, 660, 285)
