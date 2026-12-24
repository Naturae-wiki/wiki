"""A flash at the middle of a moving carriage, in the carriage frame and in the ground frame.

World lines of the two walls and of the light, computed for v = 0.5 c. In the carriage frame the
light reaches both walls at the same time; in the ground frame it reaches the rear wall first.
The dashed line joins the two arrivals: it is a line of constant t', with slope v/c.
Used by content/relativity/special-relativity/relativity-of-simultaneity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/carriage-flash-two-frames.py
"""
from math import hypot, sqrt
from pathlib import Path

W, H = 660, 360
B = 0.5                     # speed of the carriage over c
G = 1 / sqrt(1 - B * B)
HALF = 1.0                  # half of the proper length of the carriage
U = 100                     # pixels per unit of length
Y0 = 300                    # pixel row of time zero
TOP = 2.3                   # largest ct drawn

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(pts, color=INK, w=1.5, dash=""):
    """Open polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}/>'


def area(pts, color, opacity=0.2, stroke="none"):
    """Filled polygon."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="1.5"/>'


def dot(x, y, color=INK, r=4.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Arrow from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    head = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, w, dash) + area(head, color, 1)


def write(parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")




def to_ground(ct, x):
    """Carriage frame -> ground frame (inverse Lorentz transformation)."""
    return G * (ct + B * x), G * (x + B * ct)


def panel(x0, wall_speed, half, rear, front, names, title):
    """World lines about the pixel column x0; rear and front are the arrival events (ct, x)."""
    def p(ct, x):
        return x0 + U * x, Y0 - U * ct

    s = text(x0 + 25, 22, title)
    right = x0 + (185 if wall_speed else 145)
    s += arrow(x0 - 125, Y0, right, Y0, w=1.2) + arrow(x0, Y0 + 6, x0, 38, w=1.2)
    s += text(right, Y0 + 20, names[0], anchor="end") + text(x0 - 8, 48, names[1], anchor="end")
    top = min(TOP, (1.8 - half) / wall_speed if wall_speed else TOP)
    strip = [p(0, -half), p(0, half), p(top, half + wall_speed * top), p(top, -half + wall_speed * top)]
    s += area(strip, BLUE, 0.12)
    s += line([strip[0], strip[3]], BLUE, 2.5) + line([strip[1], strip[2]], BLUE, 2.5)
    s += line([p(0, 0), p(*rear)], OCHRE, 3) + line([p(0, 0), p(*front)], OCHRE, 3)
    s += line([p(*rear), p(*front)], RED, 2, "7 4")
    s += dot(*p(0, 0), OCHRE, 6) + dot(*p(*rear), RED, 5.5) + dot(*p(*front), RED, 5.5)
    s += text(x0 - U * half, Y0 + 20, "rear") + text(x0 + U * half, Y0 + 20, "front")
    return s, p


rear, front = (HALF, -HALF), (HALF, HALF)
out = []
s, p = panel(150, 0, HALF, rear, front, ("x′", "ct′"), "Carriage frame: both at once")
out.append(s + text(*p(1.08, 0.5), "same ct′", RED))
r, f = to_ground(*rear), to_ground(*front)
s, p = panel(460, B, HALF / G, r, f, ("x", "ct"), f"Ground frame, v = {B} c: rear first")
out.append(s)
for ct, x in (r, f):        # read the two times on the axis
    out.append(line([p(ct, x), p(ct, 0)], INK, 1, "2 3"))
    side = "start" if x < 0 else "end"
    out.append(text(p(ct, 0)[0] + (7 if x < 0 else -7), p(ct, 0)[1] + (15 if x < 0 else 5), f"{ct:.2f}", INK, side))
out.append(text(330, 346, "Blue: walls. Thick ochre: light. Dashed red: events at the same carriage time."))
write(out)
