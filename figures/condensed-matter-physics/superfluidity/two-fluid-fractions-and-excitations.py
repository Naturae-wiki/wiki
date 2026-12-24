"""Left: normal and superfluid fractions of helium-4. Right: its excitation spectrum.

Left: recommended values at saturated vapour pressure from Donnelly and Barenghi (points) and the
normal fraction carried by an ideal gas of phonons and rotons (line, Landau's formula). Right: the
phonon line, the roton parabola and a smooth interpolation between them, with the line from the
origin whose slope is Landau's critical velocity.
Used by content/condensed-matter-physics/superfluidity/superfluid-helium-4.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/superfluidity/two-fluid-fractions-and-excitations.py
"""
from math import exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 320
HBAR, KB = 1.054571817e-34, 1.380649e-23
M = 6.6464731e-27                                   # mass of a helium-4 atom, kg
RHO, C = 145.0, 238.0                               # density (kg/m3) and speed of sound (m/s)
GAP, Q0, MU = 8.65, 19.2, 0.16 * M                  # roton gap (K), wave number (1/nm), mass
T_LAMBDA = 2.177
# Temperature (K) and normal fraction, recommended values.
DATA = [(1.0, .007), (1.1, .014), (1.2, .026), (1.3, .045), (1.5, .111), (1.6, .162), (1.7, .229),
        (1.8, .313), (1.9, .420), (2.0, .553), (2.1, .741), (2.17, .950)]


def normal(t):
    """Normal fraction of an ideal gas of rotons and phonons at temperature t."""
    p0 = HBAR * Q0 * 1e9
    rotons = (2 * sqrt(MU) * p0**4 * exp(-GAP / t)
              / (3 * (2 * pi) ** 1.5 * sqrt(KB * t) * HBAR**3))
    phonons = 2 * pi**2 * (KB * t) ** 4 / (45 * HBAR**3 * C**5)
    return (rotons + phonons) / RHO


def energy(q):
    """Excitation energy / k_B in kelvin at wave number q (1/nm)."""
    slope = HBAR * C * 1e9 / KB
    curv = HBAR**2 * 1e18 / (2 * MU * KB)
    if q <= 5:
        return slope * q
    if q >= 17.5:
        return GAP + curv * (q - Q0) ** 2
    # Two cubic pieces through the maximum, about 13.8 K at 11 per nm.
    if q < 11:
        a, b, ya, yb, da, db = 5, 11, slope * 5, 13.8, slope, 0
    else:
        a, b, ya, yb, da, db = 11, 17.5, 13.8, GAP + curv * 1.7**2, 0, -2 * curv * 1.7
    s, h = (q - a) / (b - a), b - a
    return ((2 * s**3 - 3 * s**2 + 1) * ya + (s**3 - 2 * s**2 + s) * h * da
            + (3 * s**2 - 2 * s**3) * yb + (s**3 - s**2) * h * db)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    return f'<tspan dy="3" font-size="9">{s}</tspan>'


def tx(t):
    return 56 + (t - 0.8) / 1.5 * 262


def fy(f):
    return 258 - f * 218


def qx(q):
    return 400 + q / 25 * 262


def ey(e):
    return 258 - e / 17 * 218


def line(points):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{tx(.8)} 34V258H{tx(2.3)}M{qx(0)} 34V258H{qx(25)}'
       + "".join(f"M{tx(.8)} {fy(k / 4):.1f}h-4" for k in range(5))
       + "".join(f"M{tx(k / 10):.1f} 258v4" for k in range(8, 24, 2))
       + "".join(f"M{qx(0)} {ey(k):.1f}h-4" for k in range(0, 16, 5))
       + "".join(f"M{qx(k):.1f} 258v4" for k in range(0, 26, 5)) + '"/>',
       f'<path d="M{tx(T_LAMBDA):.1f} 34V258" stroke-dasharray="3 4"/>']
temps = [0.8 + k * 0.05 for k in range(29)]
out.append(f'<polyline points="{line((tx(t), fy(normal(t))) for t in temps)}" stroke="{RED}" '
           f'stroke-width="2"/>')
# Spectrum: solid where the phonon and roton formulas hold, dashed in between.
for lo, hi, style in ((0, 5, ""), (5, 17.5, ' stroke-dasharray="6 4"'), (17.5, 21.5, "")):
    qs = [lo + (hi - lo) * k / 24 for k in range(25)]
    out.append(f'<polyline points="{line((qx(q), ey(energy(q))) for q in qs)}" stroke="{BLUE}" '
               f'stroke-width="2"{style}/>')
tangent = GAP / Q0 * 0.985
out.append(f'<path d="M{qx(0)} {ey(0)}L{qx(24.5):.1f} {ey(24.5 * tangent):.1f}" stroke="{RED}" '
           f'stroke-width="1.5" stroke-dasharray="2 3"/></g>')
for t, f in DATA:
    out.append(f'<circle cx="{tx(t):.1f}" cy="{fy(f):.1f}" r="4" fill="{RED}"/>')
    out.append(f'<rect x="{tx(t) - 3.5:.1f}" y="{fy(1 - f) - 3.5:.1f}" width="7" height="7" '
               f'fill="{BLUE}"/>')
out.append(f'<text x="{tx(.86):.1f}" y="{fy(.62):.1f}" fill="{BLUE}">squares: superfluid, '
           f'{it("ρ")}{sub("s")}<tspan dy="-3"> / </tspan>{it("ρ")}</text>')
out.append(f'<text x="{tx(.86):.1f}" y="{fy(.3):.1f}" fill="{RED}">circles: normal, {it("ρ")}{sub("n")}'
           f'<tspan dy="-3"> / </tspan>{it("ρ")}</text>')
out.append(f'<text x="{tx(.86):.1f}" y="{fy(.3) + 17:.1f}" fill="{RED}">line: phonon-roton gas</text>')
out.append(f'<text x="{tx(T_LAMBDA):.1f}" y="26" text-anchor="middle">λ point, 2.177 K</text>'
           f'')
out.append(f'<text x="{qx(5.3):.1f}" y="{ey(7):.1f}" fill="{BLUE}">phonons</text>')
out.append(f'<text x="{qx(18.3):.1f}" y="{ey(12.5):.1f}" fill="{BLUE}" text-anchor="middle">rotons'
           f'</text>')
out.append(f'<text x="{qx(10.6):.1f}" y="{ey(2.4):.1f}" fill="{RED}">dotted: slope '
           f'{it("v")}{sub("L")}<tspan dy="-3"> ≈ 58 m/s</tspan></text>')
out.append('<g text-anchor="end">')
out += [f'<text x="{tx(.8) - 8}" y="{fy(k / 4) + 4:.1f}">{k / 4:g}</text>' for k in range(5)]
out += [f'<text x="{qx(0) - 8}" y="{ey(k) + 4:.1f}">{k}</text>' for k in range(0, 16, 5)]
out.append('</g><g text-anchor="middle">')
out += [f'<text x="{tx(k / 10):.1f}" y="275">{k / 10:.1f}</text>' for k in range(8, 24, 2)]
out += [f'<text x="{qx(k):.1f}" y="275">{k}</text>' for k in range(0, 26, 5)]
out.append(f'<text x="{tx(1.55):.1f}" y="298">temperature (K)</text>'
           f'<text x="{qx(12.5):.1f}" y="298">wave number p / ħ (1/nm)</text>'
           f'<text transform="translate(14 146) rotate(-90)">fraction of the density</text>'
           f'<text transform="translate(366 146) rotate(-90)">energy ε / k (K)</text></g>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
