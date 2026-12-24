"""Left: poles of the free Green function in the complex k' plane, displaced by +i epsilon, and the
closed contour that selects the outgoing wave. Right: zero-energy wave function for a repulsive
delta shell with g = 0.5: successive iterations of the Lippmann-Schwinger equation and its solution.
Used by content/quantum-mechanics/scattering/lippmann-schwinger-equation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/scattering/green-function-and-iterations.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 310
G = 0.5
X0, X1, Y0, Y1 = 390, 610, 252, 36  # right plot
RMAX = 4.0


def px(r):
    return X0 + r / RMAX * (X1 - X0)


def py(v):
    return Y0 - (v - 0.4) / 0.7 * (Y0 - Y1)


def curve(shell):
    """psi(r) = 1 - G * shell * R / max(r, R), with r in units of R."""
    pts = [0] + [1 + i * 0.1 for i in range(31)]
    return "M" + "L".join(f"{px(r):.1f} {py(1 - G * shell / max(r, 1)):.1f}" for r in pts)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">']
AX, AY = 160, 200
o.append(f'<path d="M12 {AY}H312m-7 -4l7 4l-7 4M{AX} 284V26m-4 7l4 -7l4 7"/>')
o.append(f'<path d="M36 {AY - 2}H284A124 124 0 0 0 36 {AY - 2}" stroke="{BLUE}" stroke-width="2"/>')
o.append(f'<path d="M98 {AY - 7}l10 5l-10 5M{AX + 5} {AY - 131}l-9 5l9 6" stroke="{BLUE}" stroke-width="2"/>')
o.append(f'<path d="M235 {AY - 27}l10 10m0 -10l-10 10" stroke="{RED}" stroke-width="2.4"/>')
o.append(f'<path d="M75 {AY + 17}l10 10m0 -10l-10 10" stroke="{RED}" stroke-width="2.4"/>')
o.append(f'<path d="M240 {AY + 4}v-20M80 {AY - 4}v20" stroke="{RED}" stroke-dasharray="2 2"/>')
o.append("</g>")
o.append(f'<text x="302" y="{AY + 19}">Re k′</text><text x="{AX + 9}" y="34">Im k′</text>')
o.append(f'<text x="240" y="{AY - 35}" text-anchor="middle" fill="{RED}">+k + iη/2k</text>')
o.append(f'<text x="80" y="{AY + 44}" text-anchor="middle" fill="{RED}">−k − iη/2k</text>')
o.append(f'<text x="14" y="82" fill="{BLUE}">closed contour</text>')
o.append(f'<text x="162" y="303" text-anchor="middle">only the pole at +k is enclosed</text>')
# right
o.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {Y1}V{Y0}H{X1}'
         + "".join(f"M{px(r):.1f} {Y0}v4" for r in range(5))
         + "".join(f"M{X0} {py(v / 10):.1f}h-4" for v in (4, 6, 8, 10)) + '"/>')
o.append(f'<path d="M{px(1):.1f} {Y1}V{Y0}" stroke-dasharray="2 3"/>')
shells, s = [], 1.0
for n in range(3):
    shells.append(s)
    s = 1 - G * s
styles = [(GREEN, "7 4"), (BLUE, "2 3"), (RED, "9 3 2 3")]
o.append(f'<path d="M{X0} {py(1):.1f}H{X1}" stroke="{INK}" stroke-dasharray="1 4"/>')
for sh, (c, d) in zip(shells, styles):
    o.append(f'<path d="{curve(sh)}" stroke="{c}" stroke-width="1.8" stroke-dasharray="{d}"/>')
o.append(f'<path d="{curve(1 / (1 + G))}" stroke-width="2.4"/></g>')
for r in range(5):
    o.append(f'<text x="{px(r):.1f}" y="{Y0 + 17}" text-anchor="middle">{r}</text>')
for v in (4, 6, 8, 10):
    o.append(f'<text x="{X0 - 8}" y="{py(v / 10) + 4:.1f}" text-anchor="end">{v / 10:.1f}</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 37}" text-anchor="middle">distance r / R</text>')
o.append(f'<text transform="translate(352 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
         f'wave function ψ(r)</text>')
o.append(f'<text x="{X1 + 6}" y="{py(1) + 4:.1f}">0</text>')
o.append(f'<text x="{px(1) + 5:.1f}" y="{Y0 - 8}">shell</text>')
# labels at the inner plateau, left part of the plot
for sh, name, c in ((shells[0], "1", GREEN), (shells[1], "2", BLUE), (shells[2], "3", RED)):
    y = py(1 - G * sh)
    o.append(f'<rect x="{px(0.35):.1f}" y="{y - 8:.1f}" width="14" height="16" fill="#fff"/>'
             f'<text x="{px(0.35) + 7:.1f}" y="{y + 4:.1f}" text-anchor="middle" fill="{c}">{name}</text>')
o.append(f'<path d="M{px(1.9):.1f} {py(0.63):.1f}L{px(1.07):.1f} {py(0.675):.1f}" stroke="{INK}"/>')
o.append(f'<text x="{px(1.95):.1f}" y="{py(0.62) + 4:.1f}">exact solution</text>')
o.append(f'<text x="{(X0 + X1) / 2 + 10}" y="22" text-anchor="middle">numbers: iterations of the equation</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
