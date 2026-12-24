"""CHSH combination of correlations for a pair of spin-1/2 particles in the singlet state.

The four analyser directions lie in one plane, a, b, a', b' in this order, each at the same
angle theta from the previous one. With correlation E(delta) for directions an angle delta
apart, the CHSH combination is S = E(a,b) - E(a,b') + E(a',b) + E(a',b') = 3 E(theta) - E(3 theta).
Solid: quantum mechanics, E = -cos(delta), so |S| = |3 cos(theta) - cos(3 theta)|, which reaches
2 sqrt(2) at 45 degrees. Dashed: a local hidden-variable model in which each pair carries a
common hidden direction and each outcome is the sign of the projection on the analyser, giving
E = -1 + 2 |delta| / pi; it reaches the bound 2 and never passes it.
Used by content/history-and-philosophy-of-physics/philosophy-of-physics/philosophy-of-quantum-mechanics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/philosophy-of-physics/chsh-bell-violation.py
"""
from math import cos, pi, radians, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 300
X0, X1, Y0, Y1 = 70, 470, 250, 30
S_MAX = 3.0


def e_quantum(delta):
    return -cos(delta)


def e_local(delta):
    delta = (delta + pi) % (2 * pi) - pi          # wrap to [-pi, pi)
    return -1 + 2 * abs(delta) / pi


def chsh(e, theta):
    return abs(3 * e(theta) - e(3 * theta))


def px(deg):
    return X0 + deg / 90 * (X1 - X0)


def py(s):
    return Y0 - s / S_MAX * (Y0 - Y1)


TSIRELSON = 2 * sqrt(2)
assert abs(chsh(e_quantum, radians(45)) - TSIRELSON) < 1e-12
assert all(chsh(e_local, radians(d)) <= 2 + 1e-12 for d in range(91))

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
# Region forbidden to local hidden variables (hatched) between 2 and the top of the plot.
out.append(f'<defs><pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse">'
           f'<path d="M0 8L8 0" stroke="{OCHRE}" stroke-width="1"/></pattern></defs>')
out.append(f'<rect x="{X0}" y="{Y1}" width="{X1 - X0}" height="{py(2) - Y1:.0f}" '
           f'fill="url(#h)" opacity="0.6"/>')
out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}"/>')
ticks = "".join(f"M{px(d):.0f} {Y0}v4" for d in range(0, 91, 15))
ticks += "".join(f"M{X0} {py(s):.0f}h-4" for s in range(4))
out.append(f'<path d="{ticks}"/>')
out.append(f'<path d="M{X0} {py(2):.0f}H{X1}" stroke-width="1.2"/>')
out.append(f'<path d="M{X0} {py(TSIRELSON):.0f}H{X1}" stroke="{RED}" stroke-dasharray="2 4"/>')
local = " ".join(f"{px(d):.1f},{py(chsh(e_local, radians(d))):.1f}" for d in range(0, 91, 2))
out.append(f'<polyline points="{local}" stroke="{BLUE}" stroke-width="2.5" '
           f'stroke-dasharray="8 5"/>')
quantum = " ".join(f"{px(d):.1f},{py(chsh(e_quantum, radians(d))):.1f}" for d in range(0, 91, 2))
out.append(f'<polyline points="{quantum}" stroke="{RED}" stroke-width="2.5"/>')
out.append(f'<path d="M490 62h30" stroke="{RED}" stroke-width="2.5"/>')
out.append(f'<path d="M490 112h30" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="8 5"/>')
out.append("</g>")
out.append(f'<rect x="490" y="155" width="30" height="14" fill="url(#h)" stroke="{OCHRE}"/>')
out.append(f'<circle cx="{px(45):.0f}" cy="{py(TSIRELSON):.0f}" r="5" fill="{RED}"/>')

out.append('<g text-anchor="middle">')
for d in range(0, 91, 15):
    out.append(f'<text x="{px(d):.0f}" y="{Y0 + 17}">{d}°</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}">angle θ between successive analyser '
           f'directions</text>')
out.append(f'<text transform="translate(22 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'CHSH value |S|</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for s in range(4):
    out.append(f'<text x="{X0 - 8}" y="{py(s) + 4:.0f}">{s}</text>')
out.append("</g>")
out.append(f'<text x="{px(45) + 9:.0f}" y="{py(TSIRELSON) - 7:.0f}" fill="{RED}">'
           f'2√2 ≈ {TSIRELSON:.3f} at 45°</text>')
out.append(f'<text x="{X0 + 6}" y="{py(2) + 15:.0f}">local bound |S| = 2</text>')
out.append(f'<text x="528" y="60" fill="{RED}">quantum mechanics,</text>')
out.append(f'<text x="528" y="75" fill="{RED}">singlet state</text>')
out.append(f'<text x="528" y="110" fill="{BLUE}">a local hidden-</text>')
out.append(f'<text x="528" y="125" fill="{BLUE}">variable model</text>')
out.append('<text x="528" y="160">excluded for any</text>')
out.append('<text x="528" y="175">local model</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
