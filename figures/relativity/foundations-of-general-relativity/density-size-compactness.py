"""Where general relativity matters: size of a body against its mean density.

For a uniform density rho the field equations give a curvature length L = sqrt(3 c^2/(8 pi G rho)).
The ratio (r/L)^2 equals the compactness 2GM/(r c^2) of a body of radius r. Lines of constant
compactness are drawn for 1, 1e-3, 1e-6 and 1e-9, with the Earth, the Sun, a white dwarf (1 solar
mass, 6000 km), a neutron star (1.4 solar masses, 12 km) and the Hubble sphere (H0 = 70 km/s/Mpc).
Used by content/relativity/foundations-of-general-relativity/einstein-field-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/foundations-of-general-relativity/density-size-compactness.py
"""
from math import hypot, log10, pi, sqrt
from pathlib import Path

W, H = 660, 370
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

G, C, SUN = 6.6743e-11, 299792458.0, 1.989e30
HUBBLE = 7e4 / 3.0857e22                                   # 1/s
XMIN, XMAX, YMIN, YMAX = -28, 20, 2, 28                    # powers of ten: density, radius


def p(lx, ly):
    return 70 + (lx - XMIN) / (XMAX - XMIN) * 560, 318 - (ly - YMIN) / (YMAX - YMIN) * 296


def radius(lrho, comp):
    """log10 of the radius with the given compactness at density 10**lrho."""
    return .5 * (log10(3 * C * C * comp / (8 * pi * G)) - lrho)


# region with compactness above 1
top = [p(XMIN, radius(XMIN, 1)), p(XMAX, radius(XMAX, 1)), p(XMAX, YMAX), p(XMIN, YMAX)]
out.append(path(top, "none", 0, close=True, fill="#ecd9d0"))
out.append(path([p(XMIN, YMAX), p(XMIN, YMIN), p(XMAX, YMIN)], INK, 1.4))
for comp, dash, label, at in ((1, "", "1", -20), (1e-3, "9 4", "10⁻³", -16), (1e-6, "5 4", "10⁻⁶", -12),
                              (1e-9, "2 3", "10⁻⁹", -8)):
    x1 = min(XMAX, 2 * (radius(0, comp) - YMIN))
    out.append(path([p(XMIN, radius(XMIN, comp)), p(x1, radius(x1, comp))], RED if comp == 1 else INK,
                    2.6 if comp == 1 else 1.2, dash))
    x, y = p(at, radius(at, comp))
    out.append(f'<rect x="{x - 16:.1f}" y="{y - 8:.1f}" width="32" height="16" fill="#fbf8f2"/>')
    out.append(text(x, y + 5, label, RED if comp == 1 else INK))
SUPER = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
for lx in range(-25, 20, 5):
    x, y = p(lx, YMIN)
    out += [path([(x, y), (x, y + 5)]), text(x, y + 20, "10" + str(lx).translate(SUPER))]
for ly in range(5, 28, 5):
    x, y = p(XMIN, ly)
    out += [path([(x, y), (x - 5, y)]), text(x - 8, y + 5, "10" + str(ly).translate(SUPER), anchor="end")]
BODIES = [("Earth", 5.972e24, 6.371e6, -6, 24, "end"), ("Sun", SUN, 6.957e8, 10, -58, "start"),
          ("white dwarf", SUN, 6e6, 10, -58, "start"), ("neutron star", 1.4 * SUN, 1.2e4, 0, -52, "end")]
for name, m, r, dx, dy, anchor in BODIES:
    x, y = p(log10(m / (4 / 3 * pi * r**3)), log10(r))
    if dy < 0:
        out.append(path([(x, y), (x + dx, y + dy + 5)], BLUE, 1))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{BLUE}"/>')
    out.append(text(x + dx, y + dy, name, BLUE, anchor))
x, y = p(log10(3 * HUBBLE**2 / (8 * pi * G)), log10(C / HUBBLE))
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{BLUE}"/>')
out.append(text(x + 12, y - 2, "Hubble sphere", BLUE, "start"))
out.append(text(*p(8, 21), "size exceeds curvature length", RED))
out.append(text(350, 360, "mean density (kg/m³)"))
out.append(vtext(18, 170, "radius (m)"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
