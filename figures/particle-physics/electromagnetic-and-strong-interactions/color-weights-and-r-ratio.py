"""Color-neutral combinations, and the count of colors from electron-positron annihilation.

Left: weights of the color triplet (solid arrows) and antitriplet (dashed) in the plane of the two
diagonal generators T3 and T8; r + g + b and r + anti-r both add up to zero. Right: lowest-order
R = Nc * sum of squared quark charges against centre-of-mass energy, for Nc = 1 and Nc = 3, with
steps placed at the open-charm and open-bottom thresholds (resonances are not drawn).
Used by content/particle-physics/electromagnetic-and-strong-interactions/color.md.
Run: python figures/particle-physics/electromagnetic-and-strong-interactions/color-weights-and-r-ratio.py
"""
from fractions import Fraction as F
from math import log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def t(x, y, s, anchor="middle", size=12, fill=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{fill}">{s}</text>')


# left panel
CX, CY, SC = 140, 158, 150
t(CX, 16, "color weights", size=13)
out.append(f'<path d="M{CX - 115} {CY}H{CX + 115}M{CX} {CY - 115}V{CY + 115}" stroke="{INK}" stroke-opacity=".5"/>')
t(CX + 113, CY + 17, '<tspan font-style="italic">T</tspan>₃')
t(CX - 10, CY - 104, '<tspan font-style="italic">T</tspan>₈', "end")
WT = [("r", .5, 1 / (2 * sqrt(3)), RED), ("g", -.5, 1 / (2 * sqrt(3)), GREEN), ("b", 0, -1 / sqrt(3), BLUE)]
assert abs(sum(w[1] for w in WT)) < 1e-12 and abs(sum(w[2] for w in WT)) < 1e-12
for name, a, b, col in WT:
    for s, dash, lab in ((1, "", name), (-1, ' stroke-dasharray="5 3"', name + "̄")):
        dx, dy = s * a * SC, -s * b * SC
        n = sqrt(dx * dx + dy * dy)
        ux, uy = dx / n, dy / n
        ex, ey = CX + dx, CY + dy
        out.append(f'<path d="M{CX} {CY}L{ex - 8 * ux:.1f} {ey - 8 * uy:.1f}" stroke="{col}" stroke-width="2.2"{dash}/>')
        out.append(f'<path d="M{ex:.1f} {ey:.1f}L{ex - 10 * ux - 4.5 * uy:.1f} {ey - 10 * uy + 4.5 * ux:.1f}'
                   f'L{ex - 10 * ux + 4.5 * uy:.1f} {ey - 10 * uy - 4.5 * ux:.1f}Z" fill="{col}"/>')
        off = 13 if abs(ux) > .1 else 15
        side = 12 if abs(ux) < .1 else 0
        t(ex + off * ux + side, ey + off * uy * .8 + 4, lab, size=15, fill=col)
t(CX, 296, "solid: quarks, dashed: antiquarks")
# right panel
X0, X1, Y0, Y1 = 330, 662, 262, 36
EMIN, EMAX = 1.5, 40


def x(e):
    return X0 + (X1 - X0) * log10(e / EMIN) / log10(EMAX / EMIN)


def y(r):
    return Y0 - (Y0 - Y1) * r / 4.4


t((X0 + X1) / 2, 16, "hadron to muon-pair ratio", size=13)
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for e in (2, 5, 10, 20, 40):
    out.append(f'<path d="M{x(e):.1f} {Y0}v4" stroke="{INK}"/>')
    t(x(e), Y0 + 17, e, size=11)
for r in range(5):
    out.append(f'<path d="M{X0} {y(r):.1f}h-4" stroke="{INK}"/>')
    t(X0 - 8, y(r) + 4, r, "end", 11)
t((X0 + X1) / 2, 296, "centre-of-mass energy (GeV)")
out.append(f'<text transform="translate({X0 - 27} 150) rotate(-90)" text-anchor="middle" font-style="italic">R</text>')
STEPS = [(EMIN, 3.73, F(6, 9), "u d s"), (3.73, 10.56, F(10, 9), "u d s c"), (10.56, EMAX, F(11, 9), "u d s c b")]
for nc, col, dash in ((3, RED, ""), (1, BLUE, ' stroke-dasharray="7 4"')):
    d = "M" + "L".join(f"{x(a):.1f} {y(nc * v):.1f}L{x(b):.1f} {y(nc * v):.1f}" for a, b, v, _ in STEPS)
    out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.2"{dash}/>')
    for a, b, v, q in STEPS:
        val = nc * v
        t((x(a) + x(b)) / 2, y(val) - 7, f"{val.numerator}/{val.denominator}" if val.denominator > 1 else val, fill=col)
for a, b, v, q in STEPS:
    t((x(a) + x(b)) / 2, y(0) - 8, q, size=11)
t(x(1.55), y(2.55), "three colors", "start", fill=RED)
t(x(1.55), y(1.2), "one color", "start", fill=BLUE)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
