"""Equal superposition of the two lowest states of a particle in a box, at three times.

Psi = (psi1 exp(-i E1 t/hbar) + psi2 exp(-i E2 t/hbar))/sqrt(2) in a box of width L, with
period T = h/(E2 - E1). Panels: |Psi|^2 (solid, shaded) at t = 0, T/4, T/2; the dashed curve is the
time average (|psi1|^2 + |psi2|^2)/2, the triangle marks the mean position, and the arrow
in the middle panel the direction of the probability current.
Used by content/quantum-mechanics/postulates-and-formalism/schrodinger-equation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/postulates-and-formalism/two-level-sloshing.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 720, 290
Y0, SY, BOX = 225, 52, 190              # baseline, pixels per unit of L|Psi|^2, box width in pixels
PANELS = [(35, 0.0, "0"), (265, 0.25, "T/4"), (495, 0.5, "T/2")]


def dens(u, c):
    """L |Psi|^2 at x = u L when cos(2 pi t/T) = c."""
    a, b = sin(pi * u), sin(2 * pi * u)
    return a * a + b * b + 2 * a * b * c


def text(x, y, s, colour=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="DejaVu Sans, Verdana, sans-serif">']
for x0, frac, name in PANELS:
    c = cos(2 * pi * frac)
    pts = " ".join(f"{x0 + BOX * i / 60:.1f},{Y0 - SY * dens(i / 60, c):.1f}" for i in range(61))
    out.append(f'<polyline points="{pts}" fill="{BLUE}" fill-opacity="0.15" stroke="{BLUE}" stroke-width="2.2"/>')
    if abs(c) > 1e-9:
        avg = " ".join(f"{x0 + BOX * i / 60:.1f},{Y0 - SY * dens(i / 60, 0):.1f}" for i in range(61))
        out.append(f'<polyline points="{avg}" fill="none" stroke="{INK}" stroke-dasharray="5 4"/>')
    out.append(f'<path d="M{x0} 40V{Y0}H{x0 + BOX}V40" stroke="{INK}" stroke-width="2" fill="none"/>')
    xm = x0 + BOX * (0.5 - 16 / (9 * pi * pi) * c)
    out.append(f'<path d="M{xm:.1f} {Y0 + 3}l-6 11h12z" fill="{RED}"/>')
    out.append(text(xm, Y0 + 29, "&lt;x&gt;", RED, size=12))
    out.append(text(x0 + BOX / 2, 25, f't = {name}', size=14))
    out.append(text(x0, Y0 + 46, "0", size=12) + text(x0 + BOX, Y0 + 46, "L", size=12))
out.append(text(360, Y0 + 52, 'position x'))
out.append(f'<path d="M325 92H390M382 87l8 5l-8 5" stroke="{RED}" stroke-width="2" fill="none"/>')
out.append(text(358, 80, 'current j &gt; 0', RED, size=12))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
