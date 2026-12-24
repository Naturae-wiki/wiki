"""Polarization states and Malus's law.

(a) The tip of the electric field at a fixed point, Ex = Ax cos(wt), Ey = Ay cos(wt - delta),
    for three states: linear (Ax = 1, Ay = 0.58, delta = 0, i.e. at 30 degrees to x), circular
    (Ax = Ay, delta = +90 degrees) and elliptical (Ax = 1, Ay = 0.6, delta = +45 degrees).
    Arrows show the sense of rotation as wt increases; z points out of the page, towards a
    receiver looking back at the source.
(b) Transmitted fraction against polarizer angle theta: Malus's law cos^2(theta) for linearly
    polarized input, and (1/8) sin^2(2 theta) for unpolarized light through two crossed
    polarizers with a third one at theta between them.
Used by content/optics/wave-optics/polarization-of-light.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/wave-optics/polarization-states-and-malus.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 760, 340
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def path(pts, colour, dash=None, width=2):
    d = " ".join(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}" for i, (x, y) in enumerate(pts))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{da}/>')


def arrowhead(x, y, dx, dy, colour):
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    a = (x - 9 * ux + 4.5 * uy, y - 9 * uy - 4.5 * ux)
    b = (x - 9 * ux - 4.5 * uy, y - 9 * uy + 4.5 * ux)
    out.append(f'<path d="M {x:.1f} {y:.1f} L {a[0]:.1f} {a[1]:.1f} L {b[0]:.1f} {b[1]:.1f} Z" fill="{colour}"/>')


# (a) three states, each in its own small frame
text(185, 30, "(a) path of the field tip at one point", size=13)
R = 46
for k, (ax, ay, delta, colour, dash, label) in enumerate((
        (1.0, math.tan(math.radians(30)), 0.0, RED, None, "linear, 30\u00b0"),
        (1.0, 1.0, 90.0, BLUE, "7 4", "circular"),
        (1.0, 0.6, 45.0, GREEN, "2 3", "elliptical, \u03b4 = 45\u00b0"))):
    cx, cy = 65 + 120 * k, 150
    out.append(f'<line x1="{cx - 56}" y1="{cy}" x2="{cx + 56}" y2="{cy}" stroke="{INK}" stroke-width="0.8"/>')
    out.append(f'<line x1="{cx}" y1="{cy + 56}" x2="{cx}" y2="{cy - 56}" stroke="{INK}" stroke-width="0.8"/>')
    text(cx + 60, cy + 4, "x", size=11, anchor="start")
    text(cx, cy - 60, "y", size=11)
    pt = lambda t: (cx + R * ax * math.cos(t), cy - R * ay * math.cos(t - math.radians(delta)))
    path([pt(2 * math.pi * i / 48) for i in range(49)], colour, dash)
    if delta:
        t0 = 0.9
        p, q = pt(t0), pt(t0 + 0.01)
        arrowhead(p[0], p[1], q[0] - p[0], q[1] - p[1], colour)
    else:
        for t in (0.0, math.pi):  # a line: arrows at both ends, pointing outwards
            p, q = pt(t), pt(math.pi - t)
            arrowhead(p[0], p[1], p[0] - q[0], p[1] - q[1], colour)
    text(cx, cy + 82, label, colour, 12)
text(185, 268, "z out of the page, towards the receiver", size=12)

# (b) Malus
x0, x1, y0, y1 = 470, 730, 40, 260
sx = lambda v: x0 + (x1 - x0) * v / 180
sy = lambda v: y1 - (y1 - y0) * v
out.append(f'<path d="M {x0} {y0} L {x0} {y1} L {x1} {y1}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
for v in (0, 45, 90, 135, 180):
    out.append(f'<line x1="{sx(v):.1f}" y1="{y1}" x2="{sx(v):.1f}" y2="{y1 + 5}" stroke="{INK}"/>')
    text(sx(v), y1 + 19, f"{v}\u00b0")
for v in (0, 0.25, 0.5, 0.75, 1):
    out.append(f'<line x1="{x0 - 5}" y1="{sy(v):.1f}" x2="{x0}" y2="{sy(v):.1f}" stroke="{INK}"/>')
    text(x0 - 9, sy(v) + 4, f"{v:g}", anchor="end")
text((x0 + x1) / 2, y1 + 40, "polarizer angle \u03b8", size=13)
text(x0 - 46, 150, "I / I\u2080", size=13, extra=f' transform="rotate(-90 {x0 - 46} 150)"')
text((x0 + x1) / 2, 30, "(b) transmitted fraction", size=13)
th = [180 * i / 60 for i in range(61)]
path([(sx(t), sy(math.cos(math.radians(t)) ** 2)) for t in th], BLUE)
path([(sx(t), sy(math.sin(math.radians(2 * t)) ** 2 / 8)) for t in th], RED, "6 4")
text(sx(100), sy(0.55), "Malus: cos\u00b2\u03b8", BLUE, 12, "start")
text(sx(6), sy(0.16), "3 polarizers", RED, 12, "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
