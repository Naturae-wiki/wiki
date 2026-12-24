"""A boost moves events along hyperbolas, and rapidities add like angles.

Plane (x, ct), in units where the invariant (ct)^2 - x^2 = 1. Starting from the event (ct, x) =
(1, 0), a boost of rapidity phi along x gives (cosh phi, sinh phi): the point slides along the
hyperbola and never crosses the light cone (dashed). Two successive boosts of speed 0.6 c
(rapidity ln 2 each) are marked, with gamma = cosh phi and beta = tanh phi computed here.
Used by content/algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/lorentz-boost-rapidity.py
"""
from math import atanh, cosh, sinh, tanh
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 310
S = 80                    # pixels per unit
OX, OY = 205, 262         # pixel position of the origin
LIM = 2.5                 # the plot shows |x| < LIM and 0 < ct < LIM

PHI1 = atanh(0.6)         # rapidity of one boost at 0.6 c (= ln 2)
POINTS = [(0.0, RED, "no boost"), (PHI1, BLUE, "one boost"), (2 * PHI1, GREEN, "two boosts")]


def px(x):
    return round(OX + x * S)


def py(ct):
    return round(OY - ct * S)


def marker(i, x, y, color):
    if i == 0:
        return f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>'
    if i == 1:
        return f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="{color}"/>'
    return f'<polygon points="{x},{y - 7} {x - 6},{y + 5} {x + 6},{y + 5}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{px(-LIM)} {OY}H{px(LIM)}M{OX} {OY}V{py(LIM)}"/>']
ticks = "".join(f"M{px(k)} {OY}v4" for k in (-2, -1, 1, 2))
ticks += "".join(f"M{OX} {py(k)}h-4" for k in (1, 2))
out.append(f'<path d="{ticks}"/>')
out.append(f'<path d="M{px(-LIM)} {py(LIM)}L{OX} {OY}L{px(LIM)} {py(LIM)}" stroke-dasharray="6 4"/>')
phis = [-1.55 + 3.1 * i / 40 for i in range(41)]
hyp = " ".join(f"{px(sinh(p))},{py(cosh(p))}" for p in phis)
out.append(f'<polyline points="{hyp}" stroke-width="2"/>')
for phi, color, _ in POINTS:
    out.append(f'<path d="M{OX} {OY}L{px(sinh(phi))} {py(cosh(phi))}" stroke="{color}" '
               f'stroke-width="1.5"/>')
out.append("</g>")
for i, (phi, color, _) in enumerate(POINTS):
    out.append(marker(i, px(sinh(phi)), py(cosh(phi)), color))

out.append('<g text-anchor="middle">')
for k in (-2, -1, 1, 2):
    out.append(f'<text x="{px(k)}" y="{OY + 18}">{str(k).replace("-", "−")}</text>')
out.append(f'<text x="{OX}" y="{OY + 38}">x</text>')
out.append("</g>")
for k in (1, 2):
    out.append(f'<text x="{OX - 16}" y="{py(k) + 4}">{k}</text>')
out.append(f'<text x="{OX - 26}" y="{py(LIM) + 6}">ct</text>')
out.append(f'<text x="{px(-2.5)}" y="{py(1.2)}">light cone</text>')
out.append(f'<text x="{px(-2.5)}" y="{py(1.2) + 16}">x = −ct</text>')
out.append(f'<text x="{px(0.12)}" y="{py(2.4)}">(ct)² − x² = 1</text>')

# Table of the three marked events.
TX, TY = 424, 60
out.append(f'<text x="{TX}" y="{TY - 26}">(ct, x) = (cosh φ, sinh φ)</text>')
for i, (phi, color, name) in enumerate(POINTS):
    y = TY + i * 62
    out.append(marker(i, TX + 6, y - 4, color))
    out.append(f'<text x="{TX + 20}" y="{y}" fill="{color}">{name}: φ = {phi:.4f}</text>'.replace("0.0000", "0"))
    out.append(f'<text x="{TX + 20}" y="{y + 17}">(ct, x) = ({cosh(phi):.4g}, {sinh(phi):.4g})</text>')
    out.append(f'<text x="{TX + 20}" y="{y + 34}">β = tanh φ = {tanh(phi):.4g}</text>')
out.append(f'<text x="{TX}" y="{TY + 196}">φ adds: {PHI1:.4f} + {PHI1:.4f} = {2 * PHI1:.4f}</text>')
out.append(f'<text x="{TX}" y="{TY + 213}">β does not: 0.6 + 0.6 ≠ {tanh(2 * PHI1):.4g}</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
