"""Resistance minimum and growth of the Kondo coupling.

Left: a T^5 phonon term plus impurity term c*(r - ln T) for three impurity concentrations c.
T is in units of T1, the temperature of the minimum for c = 1; the vertical scale is arbitrary.
The minimum is at T/T1 = c^(1/5).
Right: dimensionless coupling against temperature for a bandwidth D and |g0| = 0.09. The scaling
law g = g0/(1 - g0 ln(D/kT)) is compared with Kondo's first logarithm g0(1 + g0 ln(D/kT)); the
ferromagnetic coupling follows the same law with g0 = -0.09.
Used by content/condensed-matter-physics/many-body-physics/kondo-effect.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/many-body-physics/kondo-resistivity-and-coupling.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 300
Y0, Y1 = 248, 36
G0, R = 0.09, 1.6


def line(points, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" '
            f'stroke="{color}" stroke-width="2"{d}/>')


def lx(t):
    return 40 + t / 2 * 262


def ly(rho):
    return Y0 - rho / 11 * (Y0 - Y1)


def rho(t, c):
    return t ** 5 / 5 + c * (R - log(t))


def rx(dec):
    """log10(T/TK) -> column."""
    return 396 + (dec + 1) / 6 * 244


def ry(g):
    return Y0 - (g + 0.2) / 1.2 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M40 {Y1}V{Y0}H302M396 {Y1}V{Y0}H640" fill="none" stroke="{INK}"/>')

# --- Left ---
ts = [0.12 + 0.03 * i for i in range(63)]
out.append(line([(lx(t), ly(t ** 5 / 5)) for t in ts], INK, "1 4"))
for c, color, dash in ((1, GREEN, "2 4"), (2, BLUE, "7 4"), (3, RED, "")):
    out.append(line([(lx(t), ly(rho(t, c))) for t in ts if rho(t, c) < 11], color, dash))
    tm = c ** 0.2
    out.append(f'<circle cx="{lx(tm):.1f}" cy="{ly(rho(tm, c)):.1f}" r="4" fill="{color}"/>')
    out.append(f'<text x="{lx(0.62):.1f}" y="{ly(rho(0.62, c)) - 8:.1f}" fill="{color}">c = {c}</text>')
out.append(f'<text x="{lx(0.62):.1f}" y="{Y0 - 6}">c = 0</text>')

# --- Right ---
L0 = 1 / G0                            # ln(D / k T_K)
out.append(f'<rect x="{rx(-1):.1f}" y="{Y1}" width="{rx(0) - rx(-1):.1f}" height="{Y0 - Y1}" '
           f'fill="{INK}" fill-opacity="0.1"/>')
out.append(f'<path d="M396 {ry(0):.1f}H640" stroke="{INK}" stroke-opacity="0.4"/>')
decs = [L0 / log(10) * i / 60 for i in range(61)]


def run(g0, dec):
    return g0 / (1 - g0 * (L0 - dec * log(10)))


out.append(line([(rx(x), ry(run(G0, x))) for x in [0.436 + 0.05 * i for i in range(88)] if x <= decs[-1]], RED))
out.append(line([(rx(x), ry(G0 * (1 + G0 * (L0 - x * log(10))))) for x in decs], BLUE, "7 4"))
out.append(line([(rx(x), ry(run(-G0, x))) for x in decs], GREEN, "2 4"))
out.append(f'<text x="{rx(0.95):.1f}" y="{ry(0.62):.1f}" fill="{RED}">antiferromagnetic,</text>'
           f'<text x="{rx(0.95):.1f}" y="{ry(0.62) + 15:.1f}" fill="{RED}">scaling</text>')
out.append(f'<text x="{rx(2.1):.1f}" y="{ry(0.24):.1f}" fill="{BLUE}">first logarithm</text>')
out.append(f'<text x="{rx(2.1):.1f}" y="{ry(-0.15):.1f}" fill="{GREEN}">ferromagnetic</text>')
out.append(f'<text x="{(rx(-1) + rx(0)) / 2:.1f}" y="60" text-anchor="middle" font-size="9">strong</text>'
           f'<text x="{(rx(-1) + rx(0)) / 2:.1f}" y="74" text-anchor="middle" font-size="9">coupling</text>')

out.append('<g text-anchor="middle">')
for t in (0, 0.5, 1, 1.5, 2):
    out.append(f'<text x="{lx(t):.1f}" y="{Y0 + 17}">{t:g}</text>')
for d, s in ((-1, "0.1"), (0, "1"), (1, "10"), (2, "10²"), (3, "10³"), (4, "10⁴"), (5, "10⁵")):
    out.append(f'<path d="M{rx(d):.1f} {Y0}v4" stroke="{INK}"/><text x="{rx(d):.1f}" y="{Y0 + 17}">{s}</text>')
out.append(f'<text x="171" y="{Y0 + 38}">temperature / minimum for c = 1</text>'
           f'<text x="518" y="{Y0 + 38}">temperature / Kondo temperature</text>')
out.append('<text transform="translate(24 142) rotate(-90)">resistivity (arbitrary units)</text>'
           '<text transform="translate(354 142) rotate(-90)">effective coupling g</text>')
out.append('</g><g text-anchor="end">')
for g in (0, 0.5, 1):
    out.append(f'<text x="390" y="{ry(g) + 4:.1f}">{g:g}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
