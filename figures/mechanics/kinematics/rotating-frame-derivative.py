"""Rates of change in a frame that turns, and the two halves of the Coriolis term.

(a) A vector A changes in the inertial frame by the part measured in the rotating frame plus the
part due to being carried round. (b) Someone walks outwards at constant speed on a turning
platform. (c) In a time dt the walking velocity turns and the velocity of the floor grows; each
change is omega v_rot dt sideways.
Used by content/mechanics/kinematics/rotating-reference-frames.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/rotating-frame-derivative.py
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path
from re import sub as sub_tags

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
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


TURN = radians(28)                   # angle omega dt turned by the frame, exaggerated


def polar(ox, oy, r, a):
    return ox + r * cos(a), oy - r * sin(a)


def arc(ox, oy, r, a, b, dash="", color=INK, width=0.8):
    line([polar(ox, oy, r, a + (b - a) * i / 12) for i in range(13)], color, width, dash)


def between(p, q, color, width=2.0, dash=""):
    arrow(p[0], p[1], q[0] - p[0], q[1] - p[1], color, width, dash)


O, LEN0, LEN1, ANG0, ANG1 = (62, 255), 130, 165, radians(35), radians(47)   # A in the frame
text(112, 20, "(a) any vector", "middle", size=13)
for a, dash in ((0, ""), (TURN, "5 4")):
    line([polar(*O, 80, a + pi / 2), O, polar(*O, 165, a)], INK, 0.8, dash)
arc(*O, 150, 0, TURN)
text(214, 222, "ω Δt", size=11)
tip, carried, new = polar(*O, LEN0, ANG0), polar(*O, LEN0, ANG0 + TURN), polar(*O, LEN1, ANG1 + TURN)
arc(*O, LEN0, ANG0, ANG0 + TURN, "2 3")
between(O, tip, INK)
between(O, new, INK)
between(tip, carried, BLUE, 2.2, "5 3")
between(carried, new, RED, 2.2)
text(89, 203, it("A") + "(" + it("t") + ")")
text(74, 78, it("A") + "(" + it("t") + " + Δ" + it("t") + ")", "middle")
text(155, 158, it("ω") + " × " + it("A") + " Δ" + it("t"), color=BLUE)
text(123, 118, "(Δ" + it("A") + ")" + sub("rot"), color=RED)
text(112, 290, "carried round, then", "middle")
text(112, 306, "changed in the frame", "middle")

C, R0, R1, VR = (262, 255), 95, 145, 45      # centre, radius before and after, walking velocity
K = VR * TURN / (R1 - R0)                    # so that omega dr and omega v_rot dt agree in scale
text(350, 20, "(b) walking outwards", "middle", size=13)
arc(*C, 170, 0, radians(80), color=INK, width=1.2)
for a, r, dash in ((0, R0, ""), (TURN, R1, "5 4")):
    line([C, polar(*C, 170, a)], INK, 0.8, dash)
    p = polar(*C, r, a)
    arrow(*p, VR * cos(a), -VR * sin(a), RED, 2.2)
    arrow(*p, -K * r * sin(a), -K * r * cos(a), BLUE, 2.2, "5 3")
    dot(*p)
dot(*C, r=2.5)
text(357, 272, it("t"), "middle")
text(373, 187, it("t") + " + Δ" + it("t"), "end")
text(384, 272, it("v") + sub("rot"), color=RED)
text(364, 236, it("ω") + " × " + it("r"), color=BLUE)
text(350, 306, "platform turning anticlockwise", "middle")

text(560, 20, "(c) two changes", "middle", size=13)
P = (490, 130)
q0, q1 = (P[0] + 2 * VR, P[1]), polar(*P, 2 * VR, TURN)
between(P, q0, RED, 2.2)
between(P, q1, RED, 2.2)
between(q0, q1, INK, 1.4)
text(530, 148, it("v") + sub("rot") + " turns", "middle", RED)
text(588, 112, it("ω v") + sub("rot", " Δ" + it("t")))
arrow(490, 215, 2 * K * R0, 0, BLUE, 2.2, "5 3")
arrow(490, 240, 2 * K * R1, 0, BLUE, 2.2, "5 3")
xa, xb = 490 + 2 * K * R0, 490 + 2 * K * R1
line([(xa, 215), (xa, 256)], INK, 0.7, "2 3")
line([(xb, 240), (xb, 256)], INK, 0.7, "2 3")
line([(xa, 256), (xb, 256)], INK, 1.4)
text(490, 203, it("ω") + " × " + it("r") + " grows", color=BLUE)
text((xa + xb) / 2 - 6, 273, it("ω v") + sub("rot", " Δ" + it("t")), "middle")
text(560, 306, "equal parts: hence the 2", "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
