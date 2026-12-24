"""Electric dipole decay rates of the n = 2 and n = 3 levels of hydrogen.

Levels are drawn in columns by orbital angular momentum (s, p, d), at their Bohr energies.
Each arrow is an allowed electric dipole transition (l changes by one), labelled with its
spontaneous emission rate A = omega^3 |d|^2 / (3 pi eps0 hbar c^3), computed here from the
exact hydrogen radial functions (infinite nuclear mass, fine structure ignored). The 2s level
has no allowed dipole decay: the dotted line marks the forbidden 2s -> 1s transition.
Used by content/atomic-molecular-optical-physics/radiation-matter-interaction/electric-dipole-transitions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/radiation-matter-interaction/hydrogen-dipole-rates.py
"""
from math import pi, sqrt
from pathlib import Path

import sympy as sp
from scipy import constants as C

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
A0 = C.physical_constants["Bohr radius"][0]
EH = C.physical_constants["Hartree energy"][0]
r = sp.symbols("r", positive=True)


def radial(n, l, n2, l2):
    """Radial integral of R_nl R_n2l2 r^3, in units of a0."""
    from sympy.physics.hydrogen import R_nl
    return float(sp.integrate(R_nl(n, l, r, 1) * R_nl(n2, l2, r, 1) * r**3, (r, 0, sp.oo)))


def rate(n, l, n2, l2):
    """Spontaneous E1 rate (1/s) from (n, l) to (n2, l2), summed over final m."""
    w = EH * 0.5 * (1 / n2**2 - 1 / n**2) / C.hbar
    d2 = radial(n, l, n2, l2) ** 2 * max(l, l2) / (2 * l + 1) * (C.e * A0) ** 2
    return w**3 * d2 / (3 * pi * C.epsilon_0 * C.hbar * C.c**3)


W, H = 640, 340
COLX = {0: 110, 1: 300, 2: 490}          # column centre for s, p, d
LEVY = {1: 300, 2: 175, 3: 60}           # pixel rows (energies not to scale: see text)
LETTER = "spd"
# (upper n, l, lower n, l, colour, dash, start x offset, end x offset)
LINES = [(2, 1, 1, 0, RED, "", -30, 30), (3, 1, 1, 0, BLUE, "8 4", -10, 10),
         (3, 0, 2, 1, GREEN, "2 3", 30, -40), (3, 2, 2, 1, OCHRE, "9 3 2 3", -30, 30),
         (3, 1, 2, 0, INK, "4 2", -40, 30)]


def fmt(a):
    """Rate like 6.27 × 10⁸ s⁻¹."""
    exp = int(f"{a:e}".split("e")[1])
    sup = str(exp).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
    return f"{a / 10**exp:.2f} × 10{sup} s⁻¹"


def arrow(x1, y1, x2, y2, col, dash):
    """Line with a filled head at (x2, y2) in the same colour."""
    L = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    bx, by = x2 - 11 * ux, y2 - 11 * uy
    p1 = (round(bx - 4 * uy), round(by + 4 * ux))
    p2 = (round(bx + 4 * uy), round(by - 4 * ux))
    st = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1} {y1}L{round(bx)} {round(by)}" stroke="{col}" stroke-width="2"{st}/>'
            f'<polygon points="{x2},{y2} {p1[0]},{p1[1]} {p2[0]},{p2[1]}" fill="{col}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
levels = [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (3, 2)]
for n, l in levels:
    x, y = COLX[l], LEVY[n]
    out.append(f'<path d="M{x - 50} {y}h100" stroke="{INK}" stroke-width="3"/>')
    out.append(f'<text x="{x - 57}" y="{y + 4}" text-anchor="end">{n}{LETTER[l]}</text>')
for l in range(3):
    out.append(f'<text x="{COLX[l]}" y="{H - 12}" text-anchor="middle">ℓ = {l}</text>')

LX, LY = 400, 196
out.append(f'<text x="{LX}" y="{LY - 18}">spontaneous rate A</text>')
for i, (n, l, n2, l2, col, dash, s0, s1) in enumerate(LINES):
    out.append(arrow(COLX[l] + s0, LEVY[n] + 3, COLX[l2] + s1, LEVY[n2] - 3, col, dash))
    y = LY + 20 * i
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{LX} {y - 4}h30" stroke="{col}" stroke-width="2"{st}/>')
    out.append(f'<text x="{LX + 38}" y="{y}" font-size="11">{n}{LETTER[l]} → {n2}{LETTER[l2]}: '
               f'{fmt(rate(n, l, n2, l2))}</text>')

# forbidden 2s -> 1s
x = COLX[0] - 20
ym = (LEVY[1] + LEVY[2]) // 2
out.append(f'<path d="M{x} {LEVY[2] + 4}V{LEVY[1] - 4}" stroke="{INK}" stroke-dasharray="1 4" '
           f'stroke-width="2"/>')
out.append(f'<path d="M{x - 7} {ym - 7}l14 14m0 -14l-14 14" stroke="{INK}" stroke-width="2"/>')
out.append(f'<text x="{x - 12}" y="{ym + 4}" text-anchor="end" font-size="11">no E1</text>')
out.append(f'<text x="{x - 12}" y="{ym + 18}" text-anchor="end" font-size="11">decay</text>')
out.append(f'<text x="{W - 10}" y="18" text-anchor="end" font-size="11">'
           f'hydrogen n = 1 to 3 (levels not to scale)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
