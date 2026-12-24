"""Constant gravity split into tangential and normal parts along a projectile's path.

Launch at 20 m/s, 60 degrees above the horizontal. The osculating circle at the top has radius
v_x^2/g = 10.2 m.
Used by content/mechanics/kinematics/tangential-and-normal-acceleration.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/projectile-acceleration-split.py
"""
from math import cos, hypot, radians, sin
from pathlib import Path
from re import sub as sub_tags

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 316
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


G, V0, TH = 9.81, 20.0, radians(60)
VX, VY0 = V0 * cos(TH), V0 * sin(TH)
X0, Y0, S, SA = 80, 285, 14.0, 9.0     # origin, pixels per metre, pixels per m/s^2
T_TOP = VY0 / G


def pos(t):
    return X0 + S * VX * t, Y0 - S * (VY0 * t - G * t * t / 2)


line([(50, Y0), (610, Y0)], INK, 0.7)
line([pos(2 * T_TOP * i / 60) for i in range(61)], INK, 1.8)
xt, yt = pos(T_TOP)
rho = S * VX**2 / G
arc = [(xt + rho * sin(radians(a)), yt + rho - rho * cos(radians(a))) for a in range(-110, 111, 5)]
line(arc, INK, 1, "2 4")
line([(xt, yt), (xt, yt + rho)], INK, 0.7)
line([(xt - 5, yt + rho), (xt + 5, yt + rho)])
text(xt, yt + rho + 19, "centre of curvature", "middle")
text(xt + 9, yt + 112, f"ρ = {VX**2 / G:.1f} m")
for name, t in (("1", 0.5), ("2", T_TOP), ("3", 2 * T_TOP - 0.5)):
    x, y = pos(t)
    vy = VY0 - G * t
    v = hypot(VX, vy)
    at, an = -G * vy / v, G * VX / v
    ux, uy = VX / v, -vy / v            # tangent, in pixels
    nx, ny = -uy, ux                    # normal towards the inside of the curve
    if abs(at) > 0.01:
        arrow(x, y, SA * at * ux, SA * at * uy, BLUE, 2, "5 3")
        arrow(x, y, SA * an * nx, SA * an * ny, RED)
        ex, ey = x + SA * at * ux, y + SA * at * uy
        line([(ex, ey), (x, y + SA * G), (x + SA * an * nx, y + SA * an * ny)], INK, 0.6, "2 3")
        side = -1 if at < 0 else 1
        text(ex + side * 6, ey - 2, it("a") + sub("t", f" = {at:.1f}".replace("-", "−")),
             "end" if side < 0 else "start", BLUE)
        text(x + SA * an * nx - side * 6, y + SA * an * ny + 3,
             it("a") + sub("n", f" = {an:.1f}"), "start" if side < 0 else "end", RED)
        arrow(x, y, 0, SA * G, INK, 1.4)
        text(x + side * 5, y + SA * G + 12, it("g"), "middle")
    else:
        arrow(x, y, 0, SA * G, RED)
        text(x - 7, y + 62, it("a") + sub("n", f" = {it('g')} = {an:.1f}"), "end", RED)
        text(x - 7, y + 78, it("a") + sub("t", " = 0"), "end", BLUE)
    dot(x, y)
    text(x + (-10 if name == "1" else 10 if name == "3" else 0), y - 9, name, "middle", size=13)
text(80, 306, "speed falls on the way up")
text(xt, 306, "components in m/s²", "middle", size=11)
text(574, 306, "speed grows on the way down", "end")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
