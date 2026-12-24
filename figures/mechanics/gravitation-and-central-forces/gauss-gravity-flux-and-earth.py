"""Gauss's law for gravity: why it holds and what it says about the Earth.

Left: a narrow cone from a mass inside a closed surface crosses it once, from a mass outside twice.
Right: field strength against radius, from the enclosed mass of the layered Earth (density polynomials
of the Preliminary Reference Earth Model), compared with a uniform sphere of the same mass.
Used by content/mechanics/gravitation-and-central-forces/gausss-law-for-gravity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/gauss-gravity-flux-and-earth.py
"""
from math import atan2, cos, hypot, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12.5" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s, sub=""):
    """Italic symbol, with an optional subscript (then the last thing in the label)."""
    low = f'<tspan dy="4" font-size="11">{sub}</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none", extra=""):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}{extra}/>')


def poly(pts, close=False):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.8, dash=""):
    """Line from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    path(poly([(x0, y0), (bx, by)]), color, width, dash)
    out.append(f'<path d="{poly([(x1, y1), (bx - 3.5 * uy, by + 3.5 * ux), (bx + 3.5 * uy, by - 3.5 * ux)], True)}" fill="{color}"/>')

# --- Left: cones through a closed surface ---
CX, CY = 135, 135


def edge(phi):
    """Closed surface r(phi) around (CX, CY), in pixels."""
    return 84 + 9 * cos(2 * phi + 0.6) + 6 * sin(3 * phi)


def inside(x, y):
    return hypot(x - CX, CY - y) < edge(atan2(CY - y, x - CX))


def crossings(x, y, deg):
    """Points where the ray from (x, y) in the direction deg crosses the surface."""
    found, was = [], inside(x, y)
    for i in range(1, 4000):
        q = (x + 0.1 * i * cos(radians(deg)), y - 0.1 * i * sin(radians(deg)))
        if inside(*q) != was:
            found.append(q)
            was = not was
    return found


path(poly([(CX + edge(k * pi / 36) * cos(k * pi / 36), CY - edge(k * pi / 36) * sin(k * pi / 36))
           for k in range(72)], True), INK, 1.8)


def cone(x, y, mid, color, half=6):
    rays = [crossings(x, y, mid + d) for d in range(-half, half + 1, half // 2)]
    n = len(rays[0])
    path(poly([(x, y)] + [r[-1] for r in rays], True), color, 1, "", color, ' fill-opacity="0.18"')
    for k in range(n):
        path(poly([r[k] for r in rays]), color, 5)
    return [rays[len(rays) // 2][k] for k in range(n)]


a, = cone(118, 150, 58, BLUE)
b, c = cone(292, 196, 176, RED, 4)
dot(118, 150, 6, BLUE)
dot(292, 196, 6, RED)
text(106, 154, it("M"), BLUE, "end")
text(302, 201, it("M′"), RED)
text(a[0] + 10, a[1] - 5, "crosses once", BLUE)
text(b[0] + 8, b[1] + 21, "in", RED)
text(c[0] - 8, c[1] + 22, "out", RED, "end")
text(20, 262, f"{it('M′')} outside: the two crossings cancel", RED)

# --- Right: field inside and outside the Earth ---
G, RE = 6.674e-11, 6371.0
LAYERS = [(1221.5, (13.0885, 0, -8.8381)), (3480, (12.5815, -1.2638, -3.6426, -5.5281)),
          (5701, (7.9565, -6.4761, 5.5283, -3.0807)), (5771, (5.3197, -1.4836)),
          (5971, (11.2494, -8.0298)), (6151, (7.1089, -3.8045)), (6346.6, (2.6910, 0.6924)),
          (6356, (2.9,)), (6368, (2.6,)), (6371, (1.02,))]


def mass(r):
    """Mass in kg inside radius r (km)."""
    total, low = 0.0, 0.0
    for top, coef in LAYERS:
        hi = min(top, r)
        if hi > low:
            total += sum(4e3 * pi * (RE * 1e3) ** 3 * q * ((hi / RE) ** (i + 3) - (low / RE) ** (i + 3)) / (i + 3)
                         for i, q in enumerate(coef))
        low = top
    return total


def g(r):
    return G * mass(r) / (r * 1e3) ** 2


def px(r):
    return 385 + r / 10000 * 260


def py(v):
    return 250 - v / 12 * 215


path(f"M385 30V250H648")
path("".join(f"M385 {py(v):.1f}h-4" for v in range(0, 13, 2)) + "".join(f"M{px(r):.1f} 250v4" for r in range(0, 10001, 2000)))
for v in range(0, 13, 2):
    text(377, py(v) + 4, str(v), INK, "end")
for r in range(0, 10001, 2000):
    text(px(r), 268, str(r // 1000), INK, "middle")
for r in (3480, RE):
    path(f"M{px(r):.1f} {py(g(r)):.1f}V250", INK, 0.9, "2 3")
path(poly([(px(0), py(0)), (px(RE), py(g(RE)))]), RED, 1.8, "6 4")
path(poly([(px(0), py(0))] + [(px(r), py(g(r))) for r in list(range(250, 6251, 250)) + [RE] + list(range(6750, 10001, 250))]), BLUE, 2.2)
dot(px(3480), py(g(3480)), 4, BLUE)
dot(px(RE), py(g(RE)), 4, BLUE)
text(px(3480) - 6, py(g(3480)) - 8, "10.7", BLUE, "middle")
text(px(RE) + 6, py(g(RE)) - 8, "9.8", BLUE)
text(px(3480) - 6, 232, "core", INK, "end")
text(px(3480) + 6, 232, "mantle")
text(px(RE) + 6, 232, "outside")
text(px(3480) + 14, 152, "uniform", RED)
text(px(3480) + 14, 167, "sphere", RED)
text(px(2400) - 16, 108, "real", BLUE, "end")
text(px(2400) - 16, 123, "Earth", BLUE, "end")
text(516, 292, "distance from the centre (1000 km)", INK, "middle")
text(372, 18, f"field strength {it('g')} (N/kg)")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
