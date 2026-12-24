"""Type B distributions and the uncertainty budget of a density measurement.

Left: rectangular and triangular densities with limits -a and a, with their standard deviations.
Right: contributions |c_i| u(x_i) to the density of a brass cylinder and their quadrature sum.
Used by content/experimental-methods/measurement-and-uncertainty/gum.md.
Writes a small hand-built SVG next to this script.
"""
from math import pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 290

m, d, h = 133.52, 20.0025, 50.02                     # g, mm, mm
rho = 4000 * m / (pi * d * d * h)                    # g/cm^3
cm, cd, ch = rho / m, -2 * rho / d, -rho / h
rows = [("calibration (B)", (cd + ch) * 0.010), ("diameter scatter (A)", cd * 0.0212132 / sqrt(8)),
        ("display (B)", cd * 0.01 / sqrt(12)), ("height (B)", ch * 0.02 / sqrt(3)),
        ("mass (B)", cm * 0.010)]
rows = [(n, abs(v)) for n, v in rows]
uc = sqrt(sum(v * v for _, v in rows))


def X(x):                                            # x in units of a
    return 145 + 100 * x


def Y(p):                                            # density in units of 1/a
    return 225 - 165 * p


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     '<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" '
     f'patternTransform="rotate(45)"><path d="M0 0V6" stroke="{INK}" stroke-width="2"/></pattern></defs>',
     f'<g fill="none" stroke="{INK}"><path d="M20 {Y(0)}H270"/>',
     f'<path d="M{X(-1)} {Y(0)}V{Y(.5)}H{X(1)}V{Y(0)}" stroke="{BLUE}" stroke-width="2.2"/>',
     f'<path d="M{X(-1)} {Y(0)}L{X(0)} {Y(1)}L{X(1)} {Y(0)}" stroke="{RED}" stroke-width="2.2" '
     'stroke-dasharray="7 4"/>']
for s, c, dash in ((1 / sqrt(3), BLUE, ""), (1 / sqrt(6), RED, ' stroke-dasharray="4 3"')):
    for g in (-1, 1):
        o.append(f'<path d="M{X(g * s):.1f} {Y(0)}v-34" stroke="{c}" stroke-width="2"{dash}/>')
o.append('</g><g text-anchor="middle">')
o.append(f'<text x="{X(-1)}" y="{Y(0) + 18}">−a</text><text x="{X(0)}" y="{Y(0) + 18}">0</text>'
         f'<text x="{X(1)}" y="{Y(0) + 18}">a</text>'
         f'<text x="{X(0)}" y="{Y(0) + 42}">deviation from the estimate</text>'
         f'<text x="{X(0)}" y="24" font-weight="bold">probability density</text></g>')
o.append(f'<text x="{X(.26)}" y="{Y(.95)}" fill="{RED}">triangle:</text>'
         f'<text x="{X(.26)}" y="{Y(.95) + 18}" fill="{RED}">u = 0.41 a</text>')
o.append(f'<text x="18" y="{Y(.56)}" fill="{BLUE}">rectangle:</text>')
o.append(f'<text x="{X(.52)}" y="{Y(.56)}" fill="{BLUE}">u = 0.58 a</text>')

x0, sc = 448, 12000
o.append('<text x="475" y="24" text-anchor="middle" font-weight="bold">'
         'contribution to u(ρ), in g/cm³</text>')
for i, (n, v) in enumerate(rows + [("combined", uc)]):
    y = 50 + 31 * i + (10 if n == "combined" else 0)
    fill = "url(#h)" if n == "combined" else (RED if "(A)" in n else BLUE)
    o.append(f'<rect x="{x0}" y="{y}" width="{v * sc:.1f}" height="18" fill="{fill}" stroke="{INK}"/>')
    o.append(f'<text x="{x0 - 8}" y="{y + 14}" text-anchor="end">{n}</text>')
    o.append(f'<text x="{x0 + 6 + v * sc:.1f}" y="{y + 14}">{v:.4f}</text>')
o.append(f'<path d="M{x0} 40V245" stroke="{INK}"/></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
