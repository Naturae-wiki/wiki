"""A ball dropped in a carriage that accelerates at 3 m/s^2, from the ground and from inside.

Drop height 2 m, carriage speed at release 3 m/s. On the ground the path is a parabola; in the
carriage it is a straight line at atan(A/g) = 17 degrees from the vertical, parallel to a lamp
hanging at rest. Balls are drawn at equal time intervals.
Used by content/mechanics/kinematics/non-inertial-frames.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/accelerating-carriage-drop.py
"""
from math import atan2, cos, hypot, sin, sqrt
from pathlib import Path
from re import sub as sub_tags

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 270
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


G, A, V0, DROP = 9.81, 3.0, 3.0, 2.0
T = sqrt(2 * DROP / G)
S, FLOOR, TOP, LONG, XB = 62.0, 215, 2.4, 3.0, 1.9    # px/m; carriage height, length, ball, in m


def carriage(x, dash=""):
    line([(x, FLOOR), (x, FLOOR - S * TOP), (x + S * LONG, FLOOR - S * TOP), (x + S * LONG, FLOOR)],
         INK, 1.3, dash, close=True)


def cross(x):
    line([(x - 4, FLOOR - 4), (x + 4, FLOOR + 4)], GREEN, 2)
    line([(x - 4, FLOOR + 4), (x + 4, FLOOR - 4)], GREEN, 2)


def ball(x0, k, vx, ax):
    """Pixel position after k of 4 equal intervals, with horizontal velocity vx, acceleration ax."""
    t = T * k / 4
    return x0 + S * (XB + vx * t + ax * t * t / 2), FLOOR - S * (DROP - G * t * t / 2)


XA, XC = 22, 445
shift = S * (V0 * T + A * T * T / 2)
carriage(XA, "5 4")
carriage(XA + shift)
line([ball(XA, k / 5, V0, 0) for k in range(21)], RED, 1.6)
for k in range(5):
    dot(*ball(XA, k, V0, 0), RED, 4.5, RED if k == 4 else "#ffffff")
cross(XA + S * XB)
cross(XA + shift + S * XB)
text(XA + 6, FLOOR - S * TOP + 17, "at release", size=11)
text(XA + shift + S * LONG - 6, FLOOR - S * TOP + 17, "at landing", "end", size=11)
text(XA + (shift + S * LONG) / 2, 24, "from the ground: a parabola", "middle", size=13)

carriage(XC)
line([ball(XC, 0, 0, -A), ball(XC, 4, 0, -A)], RED, 1.6)
for k in range(5):
    dot(*ball(XC, k, 0, -A), RED, 4.5, RED if k == 4 else "#ffffff")
xb = XC + S * XB
line([(xb, FLOOR - S * DROP + 6), (xb, FLOOR)], INK, 0.8, "2 3")
cross(xb)
tilt = atan2(A, G)
hx, hy = XC + S * 0.75, FLOOR - S * TOP
line([(hx, hy), (hx, hy + 78)], INK, 0.8, "2 3")
line([(hx, hy), (hx - 62 * sin(tilt), hy + 62 * cos(tilt))], INK, 1.5)
dot(hx - 62 * sin(tilt), hy + 62 * cos(tilt), OCHRE, 6)
text(hx + 5, hy + 50, "17°")
text(xb + 5, FLOOR - 40, "17°")
text(XC + S * LONG / 2, 24, "from inside: a straight line", "middle", size=13)
text(XC + 6, hy + 92, "lamp", color=INK, size=11)
arrow(XC + S * LONG - 62, 46, 52, 0, BLUE)
text(XC + S * LONG - 68, 50, it("A") + " = 3 m/s²", "end", BLUE)
back = S * A * T * T / 2
line([(xb - back, FLOOR + 9), (xb - back, FLOOR + 14), (xb, FLOOR + 14), (xb, FLOOR + 9)])
text(xb - back / 2, FLOOR + 28, f"{A * T * T / 2:.2f} m", "middle")
back0 = XA + shift + S * XB
line([(back0 - back, FLOOR + 9), (back0 - back, FLOOR + 14), (back0, FLOOR + 14),
      (back0, FLOOR + 9)])
text(back0 - back / 2, FLOOR + 28, f"{A * T * T / 2:.2f} m", "middle")
line([(XA + S * XB, FLOOR + 9), (XA + S * XB, FLOOR + 14), (back0 - back, FLOOR + 14)])
text(XA + S * (XB + V0 * T / 2), FLOOR + 28, f"{V0 * T:.2f} m", "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
