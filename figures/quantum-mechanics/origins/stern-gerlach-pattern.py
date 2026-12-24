"""Stern-Gerlach apparatus and the deposit expected from classical and quantized moments.

Left: side view of the apparatus (schematic, deflections exaggerated). Right: density of atoms on a
plate at the end of the magnet against deflection z, in units of z0 = mu_B G L^2 / (4 k T), for a
beam with thermal speeds. With flux weighting the density of one component (z > 0) is
z0^2 / z^3 exp(-z0 / z) / 2; for classical moments of random direction it is
[2 - (s^2 + 2 s + 2) exp(-s)] / (2 z0) with s = z0 / |z|. The width of the slit is neglected.
Used by content/quantum-mechanics/origins/stern-gerlach-experiment.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/origins/stern-gerlach-pattern.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320


def quantized(z):
    """Density (units 1/z0) for moments +mu_B and -mu_B in equal numbers; z in units of z0."""
    z = abs(z)
    return 0.5 / z**3 * exp(-1 / z) if z > 0.02 else 0.0


def classical(z):
    """Density (units 1/z0) for moments of size mu_B pointing in random directions."""
    if abs(z) < 0.02:
        return 1.0
    s = 1 / abs(z)
    return (2 - (s * s + 2 * s + 2) * exp(-s)) / 2


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# --- Left: apparatus ---
YB = 160
o.append(f'<rect x="12" y="{YB - 22}" width="44" height="44" fill="none" stroke="{INK}" stroke-width="2"/>'
         f'<rect x="53" y="{YB - 3}" width="6" height="6" fill="#fff"/>')
for x in (88, 118):
    o.append(f'<path d="M{x} {YB - 32}V{YB - 4}M{x} {YB + 4}V{YB + 32}" stroke="{INK}" stroke-width="3"/>')
o.append(f'<path d="M146 88H270V128L208 128H146z" fill="#e6e1d8" stroke="{INK}"/>'
         f'<path d="M146 192H270V232H146z" fill="#e6e1d8" stroke="{INK}"/>')
o.append('<g text-anchor="middle">'
         '<text x="208" y="105">pole with</text><text x="208" y="120">sharp edge</text>'
         '<text x="208" y="209">pole with</text><text x="208" y="224">groove</text>'
         f'<text x="34" y="{YB + 40}">oven</text><text x="103" y="{YB + 50}">slits</text>'
         f'<text x="290" y="76">plate</text></g>')
o.append(f'<path d="M58 {YB}H146" stroke="{INK}" stroke-width="1.6"/>')
o.append(f'<path d="M146 {YB}Q208 {YB} 270 {YB - 24}L282 {YB - 29}" fill="none" stroke="{RED}" stroke-width="2"/>'
         f'<path d="M146 {YB}Q208 {YB} 270 {YB + 24}L282 {YB + 29}" fill="none" stroke="{BLUE}" '
         f'stroke-width="2" stroke-dasharray="7 3"/>')
o.append(f'<path d="M286 84V236" stroke="{INK}" stroke-width="3"/>')
o.append(f'<path d="M24 296V256M20 263l4 -8l4 8" fill="none" stroke="{INK}"/>'
         f'<text x="34" y="268">{it("z")}: field and gradient direction</text>'
         '<text x="34" y="290">beam along the edge of the magnet</text>')

# --- Right: deposit ---
X0, X1, Y0, Y1, Z, PM = 384, 664, 256, 50, 1.4, 1.25


def px(z):
    return X0 + (z + Z) / (2 * Z) * (X1 - X0)


def py(p):
    return Y0 - p / PM * (Y0 - Y1)


o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for z in (-1, -0.5, 0, 0.5, 1):
    o.append(f'<path d="M{px(z):.1f} {Y0}v4" stroke="{INK}"/><text x="{px(z):.1f}" y="{Y0 + 17}" '
             f'text-anchor="middle">{f"{z:g}".replace("-", "−")}</text>')
zs = [i / 80 * Z for i in range(-80, 81)]
for f, color, style in ((classical, GREEN, 'stroke-dasharray="6 4"'), (quantized, RED, "")):
    pts = " ".join(f"{px(z):.1f},{py(f(z)):.1f}" for z in zs)
    o.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2" {style}/>')
o.append(f'<path d="M386 18h26" stroke="{RED}" stroke-width="2"/><text x="418" y="22">'
         f'two values, {it("μ")}<tspan font-size="9" dy="3">z</tspan><tspan dy="-3"> = ±</tspan>{it("μ")}'
         '<tspan font-size="9" dy="3">B</tspan></text>')
o.append(f'<path d="M386 36h26" stroke="{GREEN}" stroke-width="2" stroke-dasharray="6 4"/>'
         '<text x="418" y="40">random directions (classical)</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 38}" text-anchor="middle">deflection z / z₀</text>')
o.append(f'<text transform="translate(370 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
         'atoms per unit length</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
