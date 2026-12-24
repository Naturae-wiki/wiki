"""Parallel transport of a vector round a closed loop, on a plane and on a sphere.

Left: on a plane the arrow returns unchanged. Right: on a sphere it is carried from the pole N down to
the equator at A, along the equator to B and back to N, always kept parallel (it is projected on the
tangent plane at each small step). It returns turned by 90 degrees, the area of the loop (one eighth
of the sphere, pi/2 for unit radius) times the curvature 1.
Used by content/relativity/foundations-of-general-relativity/riemann-curvature-tensor.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/foundations-of-general-relativity/parallel-transport-octant.py
"""
from math import cos, hypot, pi, sin, sqrt
from pathlib import Path

W, H = 660, 330
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def path(pts, color=INK, width=1.5, dash="", arrow=False, close=False, fill="none"):
    """Polyline through pixel points, optionally with an arrowhead at its end."""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    s = f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>'
    if arrow:
        (x0, y0), (x1, y1) = pts[-2:]
        n = hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        s += (f'<polygon points="{x1:.1f},{y1:.1f} {x1 - 9 * ux - 4 * uy:.1f},{y1 - 9 * uy + 4 * ux:.1f} '
              f'{x1 - 9 * ux + 4 * uy:.1f},{y1 - 9 * uy - 4 * ux:.1f}" fill="{color}"/>')
    return s


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def vtext(x, y, s):
    return f'<text transform="translate({x:.1f} {y:.1f}) rotate(-90)" text-anchor="middle">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: a plane triangle ---
TRI = [(60, 262), (270, 262), (165, 80)]
out.append(path(TRI, INK, 1.6, close=True))
for i in range(3):
    (x0, y0), (x1, y1) = TRI[i], TRI[(i + 1) % 3]
    out.append(path([(x0, y0), (x0 + .55 * (x1 - x0), y0 + .55 * (y1 - y0))], INK, 1.6, arrow=True))
    for f in (0, .33, .7):
        x, y = x0 + f * (x1 - x0), y0 + f * (y1 - y0)
        out.append(path([(x, y), (x + 34, y - 12)], BLUE, 2.2, arrow=True))
out.append(text(165, 24, "plane: the vector returns unchanged"))

# --- Right: a sphere seen from the direction E3 (orthographic view) ---
CX, CY, R = 482, 178, 128


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def unit(a):
    n = sqrt(dot(a, a))
    return tuple(x / n for x in a)


E3 = unit((1, 1.0, .75))
E1 = unit((-E3[1], E3[0], 0))
E2 = (E3[1] * E1[2] - E3[2] * E1[1], E3[2] * E1[0] - E3[0] * E1[2], E3[0] * E1[1] - E3[1] * E1[0])


def proj(a):
    return CX + R * dot(a, E1), CY - R * dot(a, E2)


def carry(start, end, v, steps=900):
    """Points of the quarter great circle from start to end, with v kept parallel along it."""
    res = [(start, v)]
    for i in range(1, steps + 1):
        a = i / steps * pi / 2
        n = tuple(cos(a) * s + sin(a) * e for s, e in zip(start, end))
        v = unit(tuple(x - dot(v, n) * y for x, y in zip(v, n)))
        res.append((n, v))
    return res


out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
N, A, B = (0, 0, 1), (1, 0, 0), (0, 1, 0)
v = (1, 0, 0)
arrows = []
for s, e in ((N, A), (A, B), (B, N)):
    leg = carry(s, e, v)
    out.append(path([proj(n) for n, _ in leg[::90]], INK, 1.8))
    out.append(path([proj(leg[480][0]), proj(leg[500][0])], INK, 1.8, arrow=True))
    arrows += [leg[0], leg[300], leg[660]]
    v = leg[-1][1]


def draw(n, w, color, width, dash=""):
    tip = tuple(a + .3 * b for a, b in zip(n, w))
    return path([proj(n), proj(tip)], color, width, dash, arrow=True)


out += [draw(n, w, BLUE, 2.2) for n, w in arrows]
out.append(draw(N, v, RED, 3, "6 3"))
x, y = proj(N)
out.append(text(x, y + 24, "N"))
x, y = proj(A)
out.append(text(x - 10, y + 2, "A", anchor="end"))
x, y = proj(B)
out.append(text(x + 10, y + 2, "B", anchor="start"))
out.append(text(CX, 24, "sphere: it returns turned by 90°"))
out.append(text(CX - 82, 62, "start", BLUE, "end"))
out.append(text(CX + 82, 62, "end", RED, "start"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
