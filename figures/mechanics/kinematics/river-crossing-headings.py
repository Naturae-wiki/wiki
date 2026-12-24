"""A boat crossing a river, seen from the bank, with two different headings.

Boat 4 m/s relative to the water, stream 3 m/s, river 100 m wide. Left: heading straight across.
Right: heading upstream at asin(3/4) = 48.6 degrees, so that the path is straight across.
Used by content/mechanics/kinematics/relative-motion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/river-crossing-headings.py
"""
from math import hypot, sqrt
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


VB, VS, WIDTH = 4.0, 3.0, 100.0
S, SV = 1.75, 17.0                   # pixels per metre, pixels per m/s
YB, YT = 250, 250 - 1.75 * 100       # near and far bank


def panel(x0, left, right, sin_up, title):
    """Boat starting at pixel column x0, heading asin(sin_up) upstream of straight across."""
    cos_up = sqrt(1 - sin_up**2)
    wx, wy = -VB * sin_up, VB * cos_up           # velocity relative to the water
    vx, vy = wx + VS, wy                         # velocity relative to the bank
    out.append(f'<rect x="{left}" y="{YT:.0f}" width="{right - left}" height="{YB - YT:.0f}" '
               f'fill="{BLUE}" fill-opacity="0.08"/>')
    line([(left, YB), (right, YB)], INK, 1.5)
    line([(left, YT), (right, YT)], INK, 1.5)
    time = WIDTH / vy
    line([(x0, YB), (x0 + S * vx * time, YT)], INK, 1, "2 3")
    t = 5.0
    while t < time - 1e-9:
        dot(x0 + S * vx * t, YB - S * vy * t, r=3, fill="#ffffff")
        t += 5
    dot(x0 + S * vx * time, YT, r=4)
    arrow(x0, YB, SV * wx, -SV * wy, GREEN, 2.2, "6 3")
    arrow(x0 + SV * wx, YB - SV * wy, SV * VS, 0, BLUE, 2.2)
    arrow(x0, YB, SV * vx, -SV * vy, RED, 2.2)
    dot(x0, YB, r=4)
    text((left + right) / 2, 20, title, "middle", size=13)
    text((left + right) / 2, 38, f"{time:.1f} s to cross, {vx * time:.0f} m downstream", "middle")


panel(80, 20, 310, 0.0, "heading straight across")
panel(500, 360, 640, VS / VB, "heading 48.6° upstream")
text(73, 216, it("v′") + " = 4", "end", GREEN)
text(84, 174, it("V") + " = 3", color=BLUE)
text(118, 226, it("v") + " = 5", color=RED)
text(465, 237, it("v′") + " = 4", "end", GREEN)
text(451, 196, it("V") + " = 3", color=BLUE)
text(508, 226, it("v") + " = 2.65", color=RED)
arrow(215, 100, 50, 0, BLUE, 1.4)
text(240, 118, "stream", "middle", BLUE)
arrow(565, 100, 50, 0, BLUE, 1.4)
text(590, 118, "stream", "middle", BLUE)
text(330, 286, "velocities in m/s; open circles: the boat every 5 s", "middle")
line([(80, 268), (80, 262), (80 + 50 * S, 262), (80 + 50 * S, 268)])
text(80 + 50 * S + 8, 270, "50 m")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
