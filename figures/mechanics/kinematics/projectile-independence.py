"""Independence of horizontal and vertical motion, in two pictures at equal time steps.

Left: a ball dropped and a ball thrown horizontally at 10 m/s from 20 m stay level.
Right: a launch at 20 m/s and 40 degrees; the ball is always g t^2/2 below the line it would
follow without gravity.
Used by content/mechanics/kinematics/projectile-motion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/projectile-independence.py
"""
from math import cos, hypot, radians, sin, tan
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


G = 9.81
XL, YB, S = 50, 262, 10.6       # left: origin and pixels per metre
text(XL + 105, 18, "dropped and thrown sideways", "middle")
line([(XL - 20, YB), (XL + 235, YB)], INK, 1)
H0, VX = 20.0, 10.0
line([(XL + S * VX * t, YB - S * (H0 - G * t * t / 2)) for t in (i * 0.1 for i in range(21))], BLUE, 1.6)
line([(XL, YB - S * H0), (XL, YB)], RED, 1.2, "5 3")
for k in range(5):
    t = k * 0.5
    x, y = XL + S * VX * t, YB - S * (H0 - G * t * t / 2)
    if k:
        line([(XL, y), (x, y)], INK, 0.6, "2 3")
        arrow(x, y, 26, 0, OCHRE, 1.6)
        out.append(f'<rect x="{XL - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{RED}"/>')
        dot(x, y, BLUE, 5)
        text(XL - 9, y + 4 - (4 if k == 4 else 0), f"{t:.1f} s", "end", size=11)
dot(XL, YB - S * H0)
text(XL + 105, YB + 20, "level with each other at every instant", "middle", size=11)
text(XL + 112, YB - S * H0 + 14, it("v") + sub("x", " = 10 m/s, constant"), "start", OCHRE)

XR, V0, TH, SR = 350, 20.0, radians(40), 7.0    # right: origin, launch, pixels per metre
text(XR + 135, 18, "fall below the straight line", "middle")
line([(XR - 10, YB), (XR + 295, YB)], INK, 1)
T = 2 * V0 * sin(TH) / G


def ball(t):
    return XR + SR * V0 * cos(TH) * t, YB - SR * (V0 * sin(TH) * t - G * t * t / 2)


line([ball(T * i / 50) for i in range(51)], BLUE, 1.8)
line([(XR, YB), (XR + SR * V0 * cos(TH) * 2.6, YB - SR * V0 * sin(TH) * 2.6)], INK, 1, "6 4")
for k in range(1, 6):
    t = 0.5 * k
    x, y = ball(t)
    top = YB - SR * V0 * sin(TH) * t
    if k > 1:
        arrow(x, top, 0, y - top - 5, RED, 1.6)
    else:                               # too short for an arrowhead
        line([(x, top), (x, y)], RED, 1.6)
    dot(x, y, BLUE, 5)
    out.append(f'<circle cx="{x:.1f}" cy="{top:.1f}" r="3.5" fill="#fff" stroke="{INK}"/>')
    if k > 1:
        dx, dy, anchor = (5, 4, "start") if k < 5 else (-5, 52, "end")
        text(x + dx, (y + top) / 2 + dy, f"{G * t * t / 2:.1f} m", anchor, RED, 11)
dot(XR, YB)
text(XR + 58, 100, "without gravity", "start")
text(XR + 135, YB + 20, f"drop {it('g')}{it('t')}²/2 at {it('t')} = 0.5, 1.0, 1.5, 2.0, 2.5 s", "middle", size=11)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
