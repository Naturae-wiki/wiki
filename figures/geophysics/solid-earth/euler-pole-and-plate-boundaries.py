"""Rotation of a rigid plate about its Euler pole, and a section across two plate boundaries.

Left: globe in orthographic projection with small circles at 30, 60 and 90 degrees from the pole
of rotation; arrows are the projected velocities, proportional to the sine of the angular
distance. Right: schematic section (not to scale) from a mid-ocean ridge to a subduction zone;
the thickness of the oceanic plate grows as the square root of the distance from the ridge.
Used by content/geophysics/solid-earth/plate-tectonics.md.
"""

from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="middle", color=INK, size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=1.5, head=8):
    a = atan2(y2 - y1, x2 - x1)
    path(f"M{x1:.1f} {y1:.1f}L{x2 - head * 0.7 * cos(a):.1f} {y2 - head * 0.7 * sin(a):.1f}", color, width)
    p = [(x2 - head * cos(a + s), y2 - head * sin(a + s)) for s in (0.4, -0.4)]
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {p[0][0]:.1f},{p[0][1]:.1f} '
               f'{p[1][0]:.1f},{p[1][1]:.1f}" fill="{color}"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")


# --- left: globe ---
CX, CY, R = 125, 165, 98
TILT, ROLL = radians(48), radians(20)     # pole direction: from the line of sight, and in the page


def sphere(delta, lam):
    """Unit vector at angular distance delta from the pole and azimuth lam: page x, page y, depth."""
    x, y, z = sin(delta) * cos(lam), sin(delta) * sin(lam), cos(delta)
    y, z = y * cos(TILT) + z * sin(TILT), -y * sin(TILT) + z * cos(TILT)
    return x * cos(ROLL) + y * sin(ROLL), -x * sin(ROLL) + y * cos(ROLL), z


out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{BLUE}" fill-opacity="0.08" stroke="{INK}" stroke-width="1.5"/>')
for deg, starts in ((30, (190, 270, 350)), (60, (205, 250, 295)), (90, (212, 250, 288))):
    d = radians(deg)
    run = []
    for i in range(0, 361, 6):
        x, y, z = sphere(d, radians(i + 90))
        if z > 0:
            run.append((CX + R * x, CY - R * y))
        elif run:
            curve(run, INK, 0.9, "3 3")
            run = []
    if len(run) > 1:
        curve(run, INK, 0.9, "3 3")
    for a in starts:                       # anticlockwise about the pole; chord of the small circle
        half = 0.19
        x1, y1, _ = sphere(d, radians(a) - half)
        x2, y2, _ = sphere(d, radians(a) + half)
        arrow(CX + R * x1, CY - R * y1, CX + R * x2, CY - R * y2, RED, 2.2, 9)
x, y, _ = sphere(0, 0)
px, py = CX + R * x, CY - R * y
out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="{INK}"/>')
text(px, py - 9, "pole")
text(CX, 26, "rotation about a pole")
text(CX, 288, "speed grows with the")
text(CX, 304, "distance from the pole")

# --- right: section ---
SEA, RIDGE, TRENCH = 95, 318, 500


def base(x):
    return SEA + 6 + 3.0 * sqrt(abs(x - RIDGE))


top = SEA + 4
pts = [(268 + 2 * i, base(268 + 2 * i)) for i in range(int((TRENCH - 268) / 2) + 1)]
out.append(f'<rect x="268" y="{top}" width="384" height="185" fill="{OCHRE}" fill-opacity="0.10"/>')
yb = base(TRENCH)
SLAB = 150                                 # length of the slab along x (and y, dip 45 degrees)
plate = (f"M268 {top}H{TRENCH}l{SLAB - 12} {SLAB - 12}l-28 28L{TRENCH - 16} {yb:.1f}L"
         + "L".join(f"{x:.0f} {y:.1f}" for x, y in reversed(pts[::4]) if x < TRENCH - 16) + "Z")
path(plate, BLUE, 1.6)
out[-1] = out[-1].replace('fill="none"', f'fill="{BLUE}" fill-opacity="0.22"')
path(f"M{TRENCH + 4} {top}L{TRENCH + 14} {top - 10}H562L574 {top - 36}L586 {top - 10}H652V{top + 46}H{TRENCH + 50}Z", GREEN, 1.6)
out[-1] = out[-1].replace('fill="none"', f'fill="{GREEN}" fill-opacity="0.22"')
path(f"M574 {top + 62}V{top - 28}", RED, 2, "4 3")
path(f"M{RIDGE - 12} {top + 78}L{RIDGE} {top + 12}L{RIDGE + 12} {top + 78}", RED, 2, "4 3")
for x, y in ((RIDGE - 7, top + 5), (RIDGE + 6, top + 6), *((TRENCH + k, top + k + 3) for k in (8, 20, 33, 46, 62, 80, 98, 118, 134))):
    path(f"M{x - 3.5:.1f} {y - 3.5:.1f}l7 7m0 -7l-7 7", INK, 1.7)
arrow(RIDGE - 10, top - 14, RIDGE - 42, top - 14, INK, 2)
arrow(RIDGE + 40, top - 14, RIDGE + 100, top - 14, INK, 2)
text(RIDGE, top - 34, "ridge")
text(TRENCH - 12, top - 12, "trench")
text(600, top - 42, "volcanic arc")
text(415, top + 21, "oceanic plate")
text(612, top + 22, "continent", color=GREEN)
text(RIDGE + 2, top + 98, "rising mantle", color=RED)
text(480, top + 105, "sinking slab", color=BLUE)
arrow(518, top + 101, 556, top + 84, BLUE, 1.3, 7)
path("M285 304l7 7m0 -7l-7 7", INK, 1.7)
text(300, 312, "earthquakes", "start")
text(460, 26, "birth and recycling of a plate")
save(660, 325)
