"""Two quarter turns of a book in opposite orders give different final positions.

The book starts flat with its cover up. Top row: 90 degrees about x, then about y. Bottom row:
about y, then about x. The axes are fixed: x to the right, y away from the viewer, z up.
Used by content/mechanics/kinematics/angular-velocity-vector.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/kinematics/finite-rotations-order.py
"""
from math import cos, hypot, radians, sin
from pathlib import Path
from re import sub as sub_tags

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 370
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


def text(x, y, s, anchor="start", color=INK, size=12):
    if "<tspan" in s and anchor != "start":     # some renderers anchor each tspan separately
        width = 0.6 * size * len(sub_tags("<[^>]*>", "", s))
        x, anchor = x - (width / 2 if anchor == "middle" else width), "start"
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


AZ, EL, S = radians(28), radians(28), 34.0          # viewing direction and pixels per unit
RIGHT = (cos(AZ), sin(AZ), 0.0)
UP = (-sin(EL) * sin(AZ), sin(EL) * cos(AZ), cos(EL))
EYE = (cos(EL) * sin(AZ), -cos(EL) * cos(AZ), sin(EL))     # from the book towards the viewer
HALF = (0.95, 1.3, 0.22)                                    # half-sizes of the book


def dotp(a, b):
    return sum(p * q for p, q in zip(a, b))


def rot(axis, p):
    """Rotate p by +90 degrees about the fixed axis x or y (right-hand rule)."""
    x, y, z = p
    return (x, -z, y) if axis == "x" else (z, y, -x)


def draw(cx, cy, turns):
    def place(p):
        for axis in turns:
            p = rot(axis, p)
        return p

    def proj(p):
        q = place(p)
        return cx + S * dotp(q, RIGHT), cy - S * dotp(q, UP)

    for k in range(3):
        for sign in (1, -1):
            n = [0, 0, 0]
            n[k] = sign
            if dotp(place(n), EYE) <= 1e-9:         # face turned away
                continue
            i, j = (k + 1) % 3, (k + 2) % 3
            pts = []
            for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
                p = [0, 0, 0]
                p[k], p[i], p[j] = sign * HALF[k], a * HALF[i], b * HALF[j]
                pts.append(proj(p))
            cover = k == 2 and sign == 1
            spine = k == 0 and sign == -1
            fill = "#EBD9D4" if cover else BLUE if spine else "#ffffff"
            line(pts, INK, 1.1, "", fill, True)
            if cover:                                # a letter F, to show which way is up
                h = HALF[2]
                line([proj((-0.35, -0.75, h)), proj((-0.35, 0.8, h)), proj((0.45, 0.8, h))], RED, 3)
                line([proj((-0.35, 0.1, h)), proj((0.25, 0.1, h))], RED, 3)


def step(x, y, axis):
    arrow(x - 34, y, 68, 0, BLUE if axis == "x" else GREEN, 2, "" if axis == "x" else "5 3")
    text(x, y - 10, "90° about " + it(axis), "middle", BLUE if axis == "x" else GREEN)


for y, order in ((105, "xy"), (275, "yx")):
    draw(120, y, "")
    step(225, y, order[0])
    draw(330, y, order[0])
    step(435, y, order[1])
    draw(545, y, order)
text(120, 20, "start", "middle")
text(330, 20, "after one turn", "middle")
text(545, 20, "after both", "middle")
line([(20, 188), (640, 188)], INK, 0.5, "2 4")
ox, oy = 28, 350                                    # the fixed axes
for name, v in (("x", (1, 0, 0)), ("y", (0, 1, 0)), ("z", (0, 0, 1))):
    dx, dy = 32 * dotp(v, RIGHT), -32 * dotp(v, UP)
    arrow(ox, oy, dx, dy, INK, 1.3)
    text(ox + 1.25 * dx + 2, oy + 1.25 * dy + 4, it(name), "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
