"""Left: atoms around an edge dislocation, with a Burgers circuit. Right: vacancies in copper.

Left: a square lattice displaced by the isotropic elastic field of an edge dislocation (Poisson
ratio 0.34). Right: equilibrium vacancy fraction exp(s/k) exp(-h/kT) of copper with h = 1.17 eV and
s = 1.5 k, and the two measured points of the NIST record cited on the page.
Used by content/condensed-matter-physics/crystal-structure/crystal-defects.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/crystal-structure/edge-dislocation-and-vacancies.py
"""
from math import atan2, exp, log, log10, pi
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330
NU, A = 0.34, 27.0            # Poisson ratio of copper; pixels per lattice spacing
CX, CY = 160, 158             # pixel position of the dislocation line
K_EV = 8.617333e-5            # Boltzmann constant in eV/K
T_MELT = 1357.8


def atom(col, r):
    """Pixel position of the atom in column col and row r (half-integer; r > 0 above the core).

    Above the core the columns start at x = ..., -1, 0, 1, ...; below it column 0 is missing and
    the others start half a spacing closer. The elastic displacement then makes them join."""
    x = col if r > 0 else col - (0.5 if col > 0 else -0.5)
    r2 = x * x + r * r
    ux = (-atan2(x, r) if r > 0 else atan2(x, -r)) + x * r / (2 * (1 - NU) * r2)
    uy = -(1 - 2 * NU) / (4 * (1 - NU)) * log(r2) - (x * x - r * r) / (4 * (1 - NU) * r2)
    return CX + A * (x + ux / (2 * pi)), CY - A * (r + uy / (2 * pi))


def pts(cells):
    return " ".join("%.1f,%.1f" % atom(*c) for c in cells)


def dots(cells, color, size):
    d = "".join("M%.1f %.1fh0" % atom(*c) for c in cells)
    return f'<path d="{d}" stroke="{color}" stroke-width="{size}" stroke-linecap="round"/>'


def fraction(t):
    """Equilibrium vacancy fraction of copper at temperature t."""
    return exp(1.5 - 1.17 / (K_EV * t))


SUPER = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
ROWS = [k + 0.5 for k in range(3, -5, -1)]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# --- Left: the dislocation ---
rows = [[(c, r) for c in range(-5, 6) if c or r > 0] for r in ROWS]
out.append('<g fill="none" stroke="#b9b2a8">')
out += [f'<polyline points="{pts(row)}"/>' for row in rows]
out += [f'<polyline points="{pts([(c, r) for r in ROWS])}"/>' for c in range(-5, 6) if c]
out.append("</g>")
out.append(dots([a for row in rows for a in row if a[0]], INK, 8))
half = [(0, r) for r in ROWS if r > 0]
out.append(f'<polyline points="{pts(half)}" stroke="{RED}" stroke-width="2.5"/>')
out.append(dots(half, RED, 11))
# Burgers circuit: 6 steps right, 5 down, 6 left, 5 up; it ends one spacing short of the start.
path = ([(c, 2.5) for c in range(-3, 4)] + [(3, r - 0.5) for r in range(2, -3, -1)]
        + [(c, -2.5) for c in (2, 1, -1, -2, -3, -4)] + [(-4, r + 0.5) for r in range(-2, 3)])
out.append(f'<polyline points="{pts(path)}" fill="none" stroke="{BLUE}" stroke-width="2.5" '
           f'stroke-dasharray="7 4"/>')
(xe, ye), (xs, ys) = atom(-4, 2.5), atom(-3, 2.5)
out.append(f'<path d="M{xe:.1f} {ye - 14:.1f}H{xs:.1f}m-7 -4l7 4l-7 4" fill="none" stroke="{INK}" '
           f'stroke-width="2"/>')
out.append(f'<path d="M{CX - 8} {CY + 5}h16m-8 0v-12" fill="none" stroke="{INK}" stroke-width="2.5"/>')
bx, by = (xe + xs) / 2, ye - 27
out.append(f'<rect x="{bx - 7:.1f}" y="{by - 10:.1f}" width="14" height="13" fill="#fff"/>'
           f'<text x="{bx:.1f}" y="{by:.1f}" text-anchor="middle" font-weight="bold" '
           f'font-style="italic">b</text>')
out.append(f'<text x="{CX}" y="20" text-anchor="middle" fill="{RED}">extra half-plane</text>')
out.append(f'<text x="{CX}" y="{H - 34}" text-anchor="middle" fill="{BLUE}">dashed: Burgers circuit '
           f'(6 right, 5 down,</text>')
out.append(f'<text x="{CX}" y="{H - 18}" text-anchor="middle" fill="{BLUE}">6 left, 5 up); it misses '
           f'closing by b</text>')

# --- Right: vacancy fraction against 1000/T ---
X0, X1, Y0, Y1 = 410, 662, 268, 34


def px(t):
    return X0 + (1000 / t - 0.7) / (2.1 - 0.7) * (X1 - X0)


def py(v):
    return Y1 + (-3 - log10(v)) / 9 * (Y0 - Y1)


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}'
           + "".join(f"M{X0} {py(10.0 ** -k):.1f}h-4" for k in range(3, 13))
           + "".join(f"M{px(1000 / (v / 10)):.1f} {Y0}v4" for v in range(8, 22, 4))
           + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{px(T_MELT):.1f} {py(fraction(T_MELT)):.1f}L{px(500):.1f} '
           f'{py(fraction(500)):.1f}" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="M{px(T_MELT):.1f} {Y1}V{Y0}" stroke="{INK}" stroke-dasharray="3 4"/>')
for tc, v, err in ((1000, 0.9e-4, 0.5e-4), (1075, 1.9e-4, 0.5e-4)):
    x = px(tc + 273.15)
    out.append(f'<path d="M{x:.1f} {py(v + err):.1f}V{py(v - err):.1f}" stroke="{RED}" '
               f'stroke-width="1.5"/><rect x="{x - 3.5:.1f}" y="{py(v) - 3.5:.1f}" width="7" height="7" '
               f'fill="{RED}"/>')
for t in (1000, 700, 500):
    out.append(f'<circle cx="{px(t):.1f}" cy="{py(fraction(t)):.1f}" r="3.5" fill="{BLUE}"/>')
    side = (8, "start", -2) if t > 500 else (-8, "end", 12)
    out.append(f'<text x="{px(t) + side[0]:.1f}" y="{py(fraction(t)) + side[2]:.1f}" '
               f'text-anchor="{side[1]}">{t} K</text>')
out.append(f'<rect x="{X1 - 146}" y="{Y1 + 2}" width="7" height="7" fill="{RED}"/>'
           f'<text x="{X1 - 132}" y="{Y1 + 10}">measured</text>'
           f'<text x="{px(T_MELT) + 6:.1f}" y="{Y0 - 10}">melting</text>'
           f'<text x="{px(T_MELT) + 6:.1f}" y="{Y0 - 26}">1358 K</text>')
out.append('<g text-anchor="end">')
for k in range(3, 13, 3):
    out.append(f'<text x="{X0 - 8}" y="{py(10.0 ** -k) + 4:.1f}">10{str(-k).translate(SUPER)}'
               f'</text>')
out.append('</g><g text-anchor="middle">')
for v in range(8, 22, 4):
    out.append(f'<text x="{px(1000 / (v / 10)):.1f}" y="{Y0 + 17}">{v / 10}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 38}">1000 K / T</text>')
out.append(f'<text transform="translate({X0 - 52} {(Y0 + Y1) / 2}) rotate(-90)">vacancy fraction in '
           f'copper</text></g>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
