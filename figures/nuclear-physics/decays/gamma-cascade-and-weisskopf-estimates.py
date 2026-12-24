"""Gamma decay: the cascade of nickel-60 and the single-particle (Weisskopf) half-lives.

Left: levels of nickel-60 fed by the beta decay of cobalt-60, with the two photons of the cascade.
Right: half-life ln 2 / lambda for a nucleus with A = 100 against photon energy, for several
multipoles, with lambda(EL) = 2(L+1) / (L [(2L+1)!!]^2) alpha (3/(L+3))^2 (c/R) (kR)^(2L+1),
lambda(ML) = 10 (hbar / m_p c R)^2 lambda(EL), R = 1.2 A^(1/3) fm.
Used by content/nuclear-physics/decays/gamma-decay.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/nuclear-physics/decays/gamma-cascade-and-weisskopf-estimates.py
"""
from math import log, log10
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
ALPHA, HBARC, C, MP = 1 / 137.035999, 197.32698, 2.99792458e23, 938.272


def half_life(kind, l, e, a=100):
    """Weisskopf half-life in seconds; e in MeV."""
    r = 1.2 * a ** (1 / 3)
    ff = 1
    for k in range(1, 2 * l + 2, 2):
        ff *= k
    lam = 2 * (l + 1) / (l * ff ** 2) * ALPHA * (3 / (l + 3)) ** 2 * C / r * (e * r / HBARC) ** (2 * l + 1)
    if kind == "M":
        lam *= 10 * (HBARC / (MP * r)) ** 2
    return log(2) / lam


W, H, Y0, Y1 = 700, 350, 295, 30
X = lambda e: 380 + (log10(e) + 1) / 1.5 * 255
Y = lambda t: Y0 - (log10(t) + 18) / 28 * (Y0 - Y1)
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# --- level scheme: energy (MeV) -> row
lev = lambda e: 285 - e / 2.8236 * 225
o.append(f'<g stroke="{INK}" stroke-width="2"><path d="M20 {lev(2.8236):.1f}h70"/>'
         + "".join(f'<path d="M125 {lev(e):.1f}h120"/>' for e in (0, 1.3325, 2.5057)) + "</g>")


def arrow(x1, y1, x2, y2, col, dash=""):
    """Line with a small head drawn along its direction."""
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    p, q = (x2 - 8 * ux + 4 * uy, y2 - 8 * uy - 4 * ux), (x2 - 8 * ux - 4 * uy, y2 - 8 * uy + 4 * ux)
    return (f'<path d="M{x1:.1f} {y1:.1f}L{x2 - 6 * ux:.1f} {y2 - 6 * uy:.1f}" stroke="{col}" stroke-width="1.8" fill="none"'
            f'{dash}/><path d="M{x2:.1f} {y2:.1f}L{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}Z" fill="{col}"/>')


o.append(arrow(90, lev(2.8236), 125, lev(2.5057), INK, ' stroke-dasharray="4 3"'))
o.append(arrow(165, lev(2.5057), 165, lev(1.3325), RED) + arrow(195, lev(1.3325), 195, lev(0), BLUE))
o.append(f'<text x="20" y="{lev(2.8236) - 8:.1f}">⁶⁰Co  5⁺</text><text x="100" y="{lev(2.8236) + 2:.1f}">β⁻</text>'
         f'<text x="20" y="{lev(2.8236) + 16:.1f}">5.27 y</text>')
for e, s in ((0, "0⁺   0"), (1.3325, "2⁺   1.333"), (2.5057, "4⁺   2.506")):
    o.append(f'<text x="251" y="{lev(e) + 4:.1f}">{s}</text>')
o.append(f'<text x="172" y="{lev(1.92):.1f}" fill="{RED}">1.173 MeV, E2</text>'
         f'<text x="202" y="{lev(.66):.1f}" fill="{BLUE}">1.333 MeV, E2</text>'
         f'<text x="185" y="{lev(0) + 20:.1f}" text-anchor="middle">⁶⁰Ni (stable); energies in MeV</text>'
         '<text x="150" y="16" text-anchor="middle">cascade after cobalt-60</text>')
# --- Weisskopf lines
o.append(f'<path d="M380 {Y1}V{Y0}H635' + "".join(f"M{X(e):.1f} {Y0}v4" for e in (.1, .3, 1, 3))
         + "".join(f"M380 {Y(10.0 ** k):.1f}h-4" for k in range(-18, 11, 4)) + f'" fill="none" stroke="{INK}"/>')
for y, s in ((1, "1 s"), (3.156e7, "1 y")):
    o.append(f'<path d="M380 {Y(y):.1f}H635" stroke="{INK}" stroke-width=".6" stroke-dasharray="1 3"/>'
             f'<text x="386" y="{Y(y) + 13:.1f}" font-size="11">{s}</text>')
for kind, ls, col, dash in (("E", (1, 2, 3, 4), BLUE, ""), ("M", (1, 2, 3, 4), RED, ' stroke-dasharray="7 4"')):
    for l in ls:
        pts = [(e, half_life(kind, l, e)) for e in (.1, 10 ** .5)]
        lo = 1e10
        if pts[0][1] > lo:  # clip at the top of the plot: the lines are straight in log-log scale
            pts[0] = (pts[0][0] * (pts[0][1] / lo) ** (1 / (2 * l + 1)), lo)
        o.append(f'<path d="M{X(pts[0][0]):.1f} {Y(pts[0][1]):.1f}L{X(pts[1][0]):.1f} {Y(pts[1][1]):.1f}" '
                 f'stroke="{col}" stroke-width="1.8"{dash}/>'
                 f'<text x="640" y="{Y(pts[1][1]) + 4:.1f}" fill="{col}">{kind}{l}</text>')
x, y = X(1.3325), Y(.713e-12)
o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5"/>')
x2, y2 = X(.6617), Y(153)
o.append(f'<rect x="{x2 - 4.5:.1f}" y="{y2 - 4.5:.1f}" width="9" height="9"/>'
         f'<circle cx="396" cy="277" r="4.500"/><text x="406" y="281">⁶⁰Ni, E2</text>'
         f'<rect x="466" y="272.500" width="9" height="9"/><text x="480" y="281">¹³⁷ᵐBa, M4</text>')
o.append('<g text-anchor="middle">' + "".join(f'<text x="{X(e):.1f}" y="{Y0 + 18}">{e:g}</text>' for e in (.1, .3, 1, 3))
         + f'<text x="508" y="{Y0 + 40}">photon energy (MeV)</text>'
         '<text x="508" y="16">single-particle estimate, A = 100</text>'
         '<text transform="translate(334 162) rotate(-90)">half-life (s)</text></g><g text-anchor="end">'
         + "".join(f'<text x="373" y="{Y(10.0 ** k) + 4:.1f}">10{str(k).translate(SUP)}</text>' for k in range(-18, 11, 4))
         + "</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
