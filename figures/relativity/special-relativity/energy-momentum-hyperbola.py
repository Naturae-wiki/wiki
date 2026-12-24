"""Speed against kinetic energy, and energy against momentum, for a body of mass m.

Left: u/c against K/(m c^2), relativistic (solid) and Newtonian (dashed). Right: total energy
E/(m c^2) against p/(m c): the hyperbola E^2 = (pc)^2 + (m c^2)^2 (solid), the Newtonian
m c^2 + p^2/2m (dashed) and a massless particle E = pc (thick). The marked point in both plots is
an electron with 1 MeV of kinetic energy, computed from its mass.
Used by content/relativity/special-relativity/relativistic-dynamics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/energy-momentum-hyperbola.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 356
X0, X1, Y0 = 56, 384, 296          # left edges of the plots, common bottom
KE = 1 / 0.51099895                # 1 MeV in units of the electron rest energy
GE = 1 + KE
PE = sqrt(GE * GE - 1)


def poly(pts, color, width=2.2, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="{width}"{extra}/>')


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def a(k, u):
    return X0 + 62 * k, Y0 - 168 * u


def b(p, e):
    return X1 + 68 * p, Y0 - 68 * e


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# axes and ticks
d = f"M{X0} 26V{Y0}H{X0 + 252}M{X1} 26V{Y0}H{X1 + 262}"
d += "".join(f"M{a(k, 0)[0]:.1f} {Y0}v5" for k in range(5))
d += "".join(f"M{X0} {a(0, u)[1]:.1f}h-5" for u in (0, .5, 1, 1.5))
d += "".join(f"M{b(n, 0)[0]:.1f} {Y0}v5M{X1} {b(0, n)[1]:.1f}h-5" for n in range(4))
out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
# left
ks = [(i / 30)**2 * 4 for i in range(31)]
out.append(poly([a(0, 1), a(4.05, 1)], OCHRE, 1.6, "2 3"))
out.append(poly([a(k, sqrt(2 * k)) for k in ks if 2 * k <= 2.5], RED, 2.2, "7 4"))
out.append(poly([a(k, sqrt(1 - 1 / (1 + k)**2)) for k in ks], BLUE))
x, y = a(KE, PE / GE)
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{INK}"/>')
out.append(text(x + 4, y + 24, "electron, 1 MeV"))
out.append(text(*a(1.3, 1.5), "Newton", RED, "start"))
out.append(text(a(4, 0)[0], a(0, 1)[1] - 8, "speed of light", OCHRE, "end"))
out.append(text(a(.62, 0)[0], a(0, .52)[1], "relativity", BLUE, "start"))
# right
ps = [i / 10 for i in range(35)]
out.append(poly([b(0, 0), b(3.6, 3.6)], OCHRE, 4))
out.append(poly([b(p, 1 + p * p / 2) for p in ps if 1 + p * p / 2 <= 3.9], RED, 2.2, "7 4"))
out.append(poly([b(p, sqrt(1 + p * p)) for p in ps], BLUE))
x, y = b(PE, GE)
out.append(poly([(x, y), (x, Y0)], INK, 1.3, "3 3"))
out.append(poly([b(0, 1), (x, b(0, 1)[1])], INK, 1.3, "3 3"))
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{INK}"/>')
out.append(text(x + 8, b(0, 1.7)[1], "K", INK, "start"))
out.append(text(x + 8, b(0, .5)[1] + 4, "mc²", INK, "start"))
out.append(text(b(1.35, 0)[0], b(0, 3.45)[1], "Newton", RED, "end"))
out.append(text(b(.6, 0)[0], b(0, .2)[1], "no mass: E = pc", INK, "start"))
for k in range(5):
    out.append(text(a(k, 0)[0], Y0 + 20, k))
for u in (0, .5, 1, 1.5):
    out.append(text(X0 - 9, a(0, u)[1] + 5, f"{u:g}", anchor="end"))
for n in range(4):
    out.append(text(b(n, 0)[0], Y0 + 20, n))
    out.append(text(X1 - 9, b(0, n)[1] + 5, n, anchor="end"))
out.append(text(X0 + 126, Y0 + 44, "kinetic energy K / mc²"))
out.append(text(X1 + 126, Y0 + 44, "momentum p / mc"))
for x, s in ((16, "speed u / c"), (354, "total energy E / mc²")):
    out.append(f'<text transform="translate({x} 162) rotate(-90)" text-anchor="middle">{s}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
