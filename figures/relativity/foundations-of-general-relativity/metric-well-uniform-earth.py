"""From the metric to the weight: a uniform sphere with the mass and radius of the Earth.

Left: h_00 = -2 Phi/c^2, the departure of -g_00 from 1 with its sign changed, against the distance r
from the centre; inside Phi = -GM(3R^2 - r^2)/(2R^3), outside Phi = -GM/r. Right: the acceleration
of free fall, (c^2/2)|dh_00/dr|, computed from the left curve by finite differences.
Used by content/relativity/foundations-of-general-relativity/newtonian-limit.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/foundations-of-general-relativity/metric-well-uniform-earth.py
"""
from math import hypot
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

GM, C, R = 6.6743e-11 * 5.972e24, 299792458.0, 6.371e6


def h00(x):
    """h_00 at distance x (in units of the radius)."""
    phi = -GM * (3 - x * x) / (2 * R) if x < 1 else -GM / (x * R)
    return -2 * phi / C**2


def fall(x, d=1e-3):
    """Acceleration towards the centre, from the slope of h_00."""
    return -C**2 / 2 * (h00(x + d) - h00(max(x - d, 0))) / ((x + d - max(x - d, 0)) * R)


def p(x, h):
    return 62 + x * 62, 268 - h * 1e9 * 98


def q(x, a):
    return 392 + x * 62, 268 - a * 21


for f, vals, unit in ((p, (0, 1, 2), 1e-9), (q, (0, 5, 10), 1)):
    top = 2.4e-9 if f is p else 11.2
    x0 = f(0, 0)[0]
    a, b, y0 = f(0, 0)[0], f(1, 0)[0], f(0, 0)[1]
    out.append(f'<rect x="{a}" y="{f(0, top)[1] + 8:.1f}" width="{b - a}" height="{y0 - f(0, top)[1] - 8:.1f}" fill="#ece4d6"/>')
    out += [path([f(0, 0), f(4.2, 0)], arrow=True), path([f(0, 0), f(0, top)], arrow=True)]
    for v in vals:
        y = f(0, v * unit)[1]
        out += [path([(x0, y), (x0 - 5, y)]), text(x0 - 9, y + 5, str(v), anchor="end")]
    for x in (1, 2, 3, 4):
        out += [path([f(x, 0), (f(x, 0)[0], y0 + 5)]), text(f(x, 0)[0], y0 + 20, str(x))]
    out.append(text(f(.5, 0)[0], y0 - 8, "inside"))
    out.append(text(f(2, 0)[0], 312, "distance r / R"))
xs = [i / 20 for i in range(81)]
out.append(path([p(x, h00(x)) for x in xs], RED, 2.6))
out.append(path([q(x, fall(x)) for x in xs if x < .99] + [q(1, 9.82)] + [q(x, fall(x)) for x in xs if x > 1.01], BLUE, 2.6))
# tangent at the surface, whose slope gives the peak on the right
s = -GM / (R * R) * 2 / C**2 * R
out.append(path([p(x, h00(1) + s * (x - 1)) for x in (.45, 1.75)], INK, 1.4, "5 3"))
for f, v in ((p, h00(1)), (q, 9.82)):
    x, y = f(1, v)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{INK}"/>')
out.append(text(p(1.5, 0)[0], p(0, 1.45e-9)[1], "slope here ...", INK, "start"))
out.append(text(q(1.2, 0)[0], q(0, 9.9)[1], "... gives 9.8 m/s²", INK, "start"))
out.append(text(p(2.1, 0)[0], 20, "metric: h₀₀ in units of 10⁻⁹", RED))
out.append(text(q(2.1, 0)[0], 20, "free fall (m/s²)", BLUE))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
