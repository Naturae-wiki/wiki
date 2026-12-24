"""Two bodies with m1 = 4 m2 on orbits of eccentricity 0.4. Left: the actual motion about the centre
of mass at four instants. Right: the separation r = r2 - r1 at the same instants, drawn from a fixed
centre: the orbit of one body of mass mu. Same scale on both sides.
Used by content/mechanics/gravitation-and-central-forces/two-body-problem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/two-body-orbits.py
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript that returns to the baseline."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash="", fill="none", close=False, extra=""):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}{extra}/>'


def arrow(x0, y0, x1, y1, color=INK, width=2):
    """Straight arrow with a filled head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    tip = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, width) + line(tip, color, 1, "", color, True)


def dot(x, y, r=4, color=INK, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

A, E, F1 = 112, 0.4, 0.2          # semi-major axis of the relative orbit (pixels), eccentricity, m2/M
ANGLES = (0, 75, 180, 260)         # polar angles of the four marked instants
LEFT, RIGHT, CY = 180, 520, 138


def rel(deg):
    """Relative position r = r2 - r1, in pixels."""
    th = radians(deg)
    r = A * (1 - E * E) / (1 + E * cos(th))
    return r * cos(th), -r * sin(th)


def orbit(cx, f):
    """Closed curve of the points cx + f * r."""
    return [(cx + f * rel(d)[0], CY + f * rel(d)[1]) for d in range(0, 360, 6)]


out.append(line(orbit(LEFT, 1 - F1), RED, 2, "", "none", True))
out.append(line(orbit(LEFT, -F1), BLUE, 2, "7 3", "none", True))
out.append(line(orbit(RIGHT, 1), GREEN, 2, "", "none", True))
for i, d in enumerate(ANGLES, 1):
    x, y = rel(d)
    n = hypot(x, y)
    p1, p2 = (LEFT - F1 * x, CY - F1 * y), (LEFT + (1 - F1) * x, CY + (1 - F1) * y)
    out.append(line([p1, p2], INK, 0.8, "3 3"))
    out.append(dot(*p1, 7.5, BLUE) + dot(*p2, 4, RED))
    out.append(text(p2[0] + 13 * x / n, p2[1] + 13 * y / n + 4, i, RED, "middle"))
    out.append(text(p1[0], p1[1] + 4, i, "#fff", "middle", ' font-size="11"'))
    out.append(arrow(RIGHT, CY, RIGHT + x * (1 - 4 / n), CY + y * (1 - 4 / n), INK, 1.2))
    out.append(dot(RIGHT + x, CY + y, 4, GREEN))
    out.append(text(RIGHT + x + 13 * x / n, CY + y + 13 * y / n + 4, i, GREEN, "middle"))
cross = "".join(line([(LEFT - 5, CY - 5 * s), (LEFT + 5, CY + 5 * s)], INK, 2) for s in (1, -1))
out.append(cross + dot(RIGHT, CY, 4))
out.append(text(LEFT, 20, "two bodies in the centre-of-mass frame", INK, "middle"))
out.append(text(500, 20, f"separation {it('r')} seen from a fixed centre", INK, "middle"))
out.append(dot(62, 265, 4, RED) + text(72, 269, f"light body, {it('m')}{sub('2')}", RED))
out.append(dot(190, 265, 7.5, BLUE) + text(202, 269, f"heavy body, {it('m')}{sub('1')} = 4 {it('m')}{sub('2')}", BLUE))
out.append(line([(58, 281), (68, 291)], INK, 2) + line([(58, 291), (68, 281)], INK, 2) + text(74, 290, "centre of mass"))
out.append(dot(440, 265, 4, GREEN) + text(450, 269, f"one body, {it('μ')} = 0.8 {it('m')}{sub('2')}", GREEN))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
