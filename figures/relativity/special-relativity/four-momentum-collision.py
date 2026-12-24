"""Two collisions of equal masses with one of them at rest.

Left: four-momenta, energy against momentum in units of mc^2 and mc, for a body at 0.8 c that hits
an equal one at rest and sticks to it. The arrows add tip to tail; the sum lies on the hyperbola
of mass M = 2.31 m, not 2 m. Right: angle between the two bodies after a symmetric elastic
collision, 2 arctan sqrt(2/(gamma + 1)), against the kinetic energy of the projectile.
Used by content/relativity/special-relativity/relativistic-collisions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/four-momentum-collision.py
"""
from math import atan, degrees, log10, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 368
Y0 = 310
G = 1 / sqrt(1 - 0.8**2)
P1 = 0.8 * G                                 # momentum of the projectile over mc
M = sqrt((G + 1)**2 - P1**2)                 # mass of the compound body over m


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def poly(pts, color, width=2.2, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(a, b, color, dash=""):
    n = sqrt((b[0] - a[0])**2 + (b[1] - a[1])**2)
    ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    x, y = b
    return (poly([a, (x - 7 * ux, y - 7 * uy)], color, 2.6, dash)
            + f'<polygon points="{x:.1f},{y:.1f} {x - 11 * ux - 5 * uy:.1f},{y - 11 * uy + 5 * ux:.1f} '
              f'{x - 11 * ux + 5 * uy:.1f},{y - 11 * uy - 5 * ux:.1f}" fill="{color}"/>')


def a(p, e):
    return 54 + 100 * p, Y0 - 88 * e


def b(k, ang):
    return 400 + 60 * (log10(k) + 2), Y0 - 2.7 * ang


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
d = f"M54 22V{Y0}H314M400 22V{Y0}H648"
d += "".join(f"M{a(p, 0)[0]:.1f} {Y0}v5" for p in range(3)) + "".join(f"M54 {a(0, e)[1]:.1f}h-5" for e in range(4))
d += "".join(f"M{b(10.0**n, 0)[0]:.1f} {Y0}v5" for n in range(-2, 3))
d += "".join(f"M400 {b(1, g)[1]:.1f}h-5" for g in (0, 30, 60, 90))
out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
ps = [i / 10 for i in range(24)]
out.append(poly([a(p, sqrt(1 + p * p)) for p in ps if p < 1.65], INK, 1.4, "2 3"))
out.append(poly([a(p, sqrt(M * M + p * p)) for p in ps if p < 2.2], INK, 1.4, "2 3"))
out.append(poly([a(p, sqrt(4 + p * p)) for p in ps if p < 2.2], RED, 1.4, "8 5"))
out.append(arrow(a(0, 0), a(P1, G), BLUE))
out.append(arrow(a(P1, G), a(P1, G + 1), OCHRE))
out.append(arrow(a(0, 0), a(P1, G + 1), INK))
x, y = a(P1, G)
out.append(text(x + 4, y + 22, "moving body", BLUE, "start"))
out.append(text(x + 8, a(0, G + .5)[1] - 8, "body", OCHRE, "start"))
out.append(text(x + 8, a(0, G + .5)[1] + 9, "at rest", OCHRE, "start"))
out.append(text(a(.76, 0)[0], a(0, 1.62)[1], "sum", INK, "end"))
out.append(text(a(2.18, 0)[0], a(0, 3.18)[1] - 5, "M = 2.31 m", INK, "end"))
out.append(text(a(.1, 0)[0], a(0, 1.83)[1], "2 m", RED, "start"))
out.append(text(a(.06, 0)[0], a(0, 1.12)[1], "m", INK, "start"))
ks = [10**(i / 10 - 2) for i in range(41)]
out.append(poly([(400, b(1, 90)[1]), (640, b(1, 90)[1])], RED, 1.8, "7 4"))
out.append(poly([b(k, 2 * degrees(atan(sqrt(2 / (k + 2))))) for k in ks], BLUE, 2.4))
x, y = b(1, 2 * degrees(atan(sqrt(2 / 3))))
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{INK}"/>')
out.append(text(x + 9, y - 3, "78.5°", INK, "start"))
out.append(text(520, b(1, 90)[1] - 9, "Newton: 90°", RED))
out.append(text(b(.02, 0)[0], b(1, 70)[1], "relativity", BLUE, "start"))
for p in range(3):
    out.append(text(a(p, 0)[0], Y0 + 20, p))
for e in range(4):
    out.append(text(42, a(0, e)[1] + 5, e))
for n, s in zip(range(-2, 3), ("0.01", "0.1", "1", "10", "100")):
    out.append(text(b(10.0**n, 0)[0], Y0 + 20, s))
for g in (0, 30, 60, 90):
    out.append(text(391, b(1, g)[1] + 5, f"{g}°", anchor="end"))
out.append(text(184, Y0 + 44, "momentum p / mc"))
out.append(text(522, Y0 + 44, "kinetic energy K / mc²"))
for x, s in ((18, "energy E / mc²"), (352, "angle between the bodies")):
    out.append(f'<text transform="translate({x} 170) rotate(-90)" text-anchor="middle">{s}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
