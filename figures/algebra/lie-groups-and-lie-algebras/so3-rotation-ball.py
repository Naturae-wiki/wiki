"""The rotation group SO(3) as a ball of radius pi, sliced through the x and z axes.

A rotation by angle theta (0 <= theta <= pi) about the unit vector n is drawn at the point
theta * n. The slice is a disc of radius pi; opposite points of its rim are the same rotation.
The rotations about z, with angle from -pi to pi, fill the vertical diameter and close up into a
loop through the identified poles. Marked: the identity, the 90 degree rotations about z and x
of the worked example, and one identified pair of rim points (rotations by pi).
Used by content/algebra/lie-groups-and-lie-algebras/so3-group.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/so3-rotation-ball.py
"""
from math import pi, cos, sin, radians
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 640, 380
CX, CY = 245, 190          # pixel centre of the disc
SCALE = 150 / pi           # pixels per radian: the rim (angle pi) has radius 150 px


def to_px(ax, az):
    """Point theta*n with components (x, z) in radians -> integer pixel coordinates."""
    return round(CX + ax * SCALE), round(CY - az * SCALE)


R = round(pi * SCALE)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# disc and axes
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="#f3efe8" stroke="{INK}" stroke-width="2"/>')
out.append(f'<path d="M{CX - R - 20} {CY}H{CX + R + 20}M{CX} {CY + R + 20}V{CY - R - 20}" '
           f'stroke="{INK}" stroke-width="1" stroke-dasharray="2 3" fill="none"/>')
out.append(f'<text x="{CX + R + 24}" y="{CY + 4}" font-style="italic">x</text>')
out.append(f'<text x="{CX - 4}" y="{CY - R - 26}" font-style="italic">z</text>')
# rotations about z: theta from -pi to pi along the vertical diameter (red dashed, thick)
x0, y0 = to_px(0, -pi)
x1, y1 = to_px(0, pi)
out.append(f'<path d="M{x0} {y0}V{y1}" stroke="{RED}" stroke-width="4" stroke-dasharray="9 5" fill="none"/>')
for (x, y) in [(x0, y0), (x1, y1)]:
    out.append(f'<rect x="{x - 6}" y="{y - 6}" width="12" height="12" fill="{RED}"/>')
out.append(f'<text x="{x1 + 12}" y="{y1 - 8}" fill="{RED}">rotation by π about z</text>')
out.append(f'<text x="{x0 + 12}" y="{y0 + 20}" fill="{RED}">= rotation by π about −z (same point)</text>')
# an identified pair of rim points at 150 degrees from the x axis, joined by a thin arc of dots
phi = radians(150)
pa = to_px(pi * cos(phi), pi * sin(phi))
pb = to_px(-pi * cos(phi), -pi * sin(phi))
for (x, y) in (pa, pb):
    out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="none" stroke="{BLUE}" stroke-width="3"/>')
out.append(f'<path d="M{pa[0]} {pa[1]}L{pb[0]} {pb[1]}" stroke="{BLUE}" stroke-width="1.5" '
           f'stroke-dasharray="1 5" stroke-linecap="round" fill="none"/>')
out.append(f'<text x="{pa[0] - 92}" y="{pa[1] - 12}" fill="{BLUE}">identified</text>')
out.append(f'<text x="{pb[0] + 12}" y="{pb[1] + 18}" fill="{BLUE}">identified</text>')
# identity and the two quarter turns
ix, iy = to_px(0, 0)
out.append(f'<circle cx="{ix}" cy="{iy}" r="6" fill="{INK}"/>')
out.append(f'<text x="{ix - 66}" y="{iy + 20}">identity</text>')
for (ax, az, label, dx, dy) in [(0, pi / 2, "Rz(90°)", -78, 5), (pi / 2, 0, "Rx(90°)", -22, -14)]:
    x, y = to_px(ax, az)
    out.append(f'<polygon points="{x},{y - 8} {x - 7},{y + 5} {x + 7},{y + 5}" fill="{GREEN}"/>')
    out.append(f'<text x="{x + dx}" y="{y + dy}" fill="{GREEN}">{label}</text>')
# radius label
out.append(f'<path d="M{CX} {CY + 40}L{CX + R} {CY + 40}" stroke="{OCHRE}" stroke-width="1.5" fill="none"/>')
out.append(f'<path d="M{CX} {CY + 35}v10M{CX + R} {CY + 35}v10" stroke="{OCHRE}" stroke-width="1.5"/>')
out.append(f'<text x="{CX + R // 2 - 30}" y="{CY + 58}" fill="{OCHRE}">radius π</text>')
# legend / key on the right
lx = 450
out.append(f'<text x="{lx}" y="60">distance from centre</text>')
out.append(f'<text x="{lx}" y="78">= angle θ</text>')
out.append(f'<text x="{lx}" y="104">direction from centre</text>')
out.append(f'<text x="{lx}" y="122">= axis n</text>')
out.append(f'<text x="{lx}" y="160">opposite rim points</text>')
out.append(f'<text x="{lx}" y="178">are one rotation</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
