"""Transmission of sound across an interface, at normal incidence, from the impedance ratio.

Left: fraction of the incident intensity transmitted, T = 4 z1 z2 / (z1 + z2)^2, against the
ratio z2/z1 on a logarithmic axis; the curve is symmetric, so T is the same in both directions.
Marked: air and water (z = 413.3 and 998 * 1481 Pa s/m) and stainless steel and water
(z = 7900 * 5912 Pa s/m for steel).
Right: steel to water, with and without a matching layer of impedance sqrt(z_steel z_water) that
is a quarter wavelength thick at the frequency f0; the layer transmits everything at f0 (and at
3 f0, 5 f0, ...) and nothing extra at 2 f0.
Used by content/acoustics/acoustics/acoustic-impedance.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/acoustics/acoustics/acoustic-impedance-transmission.py
"""
from cmath import cos, sin
from math import log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
Z_AIR, Z_WATER, Z_STEEL = 413.3, 998 * 1481, 7900 * 5912   # Pa s/m (rayl)
Z_LAYER = sqrt(Z_STEEL * Z_WATER)


def t_direct(z1, z2):
    """Intensity transmission coefficient at a single interface."""
    return 4 * z1 * z2 / (z1 + z2) ** 2


def t_layer(z1, zm, z3, kl):
    """Intensity transmitted from z1 into z3 through a lossless layer zm of phase thickness kl."""
    zin = zm * (z3 * cos(kl) - 1j * zm * sin(kl)) / (zm * cos(kl) - 1j * z3 * sin(kl))
    r = (zin - z1) / (zin + z1)
    return 1 - abs(r) ** 2


W, H = 680, 300
Y0, Y1 = 250, 30
L0, L1 = 62, 310
R0, R1 = 410, 650


def lx(ratio):
    return round(L0 + (log10(ratio) + 4) / 8 * (L1 - L0))


def ly(t):
    return round(Y0 - t * (Y0 - Y1))


def rx(f):
    return round(R0 + f / 3 * (R1 - R0))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
out.append(f'<path d="M{L0} {Y1}V{Y0}H{L1}M{R0} {Y1}V{Y0}H{R1}"/>')
tk = "".join(f"M{lx(10.0 ** e)} {Y0}v4" for e in range(-4, 5, 2))
tk += "".join(f"M{L0} {ly(t / 4)}h-4M{R0} {ly(t / 4)}h-4" for t in range(5))
tk += "".join(f"M{rx(f)} {Y0}v4" for f in range(4))
out.append(f'<path d="{tk}"/>')
pts = " ".join(f"{lx(10 ** (e / 25))},{ly(t_direct(1, 10 ** (e / 25)))}" for e in range(-100, 101))
out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="2"/>')
# right panel curves
direct = t_direct(Z_STEEL, Z_WATER)
out.append(f'<path d="M{R0} {ly(direct)}H{R1}" stroke="{OCHRE}" stroke-width="2" '
           f'stroke-dasharray="6 3"/>')
pts = " ".join(f"{rx(k / 100)},{ly(t_layer(Z_STEEL, Z_LAYER, Z_WATER, pi / 2 * k / 100))}"
               for k in range(301))
out.append(f'<polyline points="{pts}" stroke="{RED}" stroke-width="2"/>')
out.append(f'<path d="M{R0 + 60} {Y1 - 12}h26" stroke="{RED}" stroke-width="2"/>'
           f'<path d="M{R0 + 60} {Y1 + 4}h26" stroke="{OCHRE}" stroke-width="2" '
           f'stroke-dasharray="6 3"/>')
out.append("</g>")
# markers on the left curve: circle for air/water, square for steel/water
ra, rs = Z_WATER / Z_AIR, Z_WATER / Z_STEEL
out.append(f'<circle cx="{lx(ra)}" cy="{ly(t_direct(1, ra))}" r="5" fill="{RED}"/>')
out.append(f'<rect x="{lx(rs) - 4}" y="{ly(t_direct(1, rs)) - 4}" width="9" height="9" '
           f'fill="{GREEN}"/>')

out.append('<g text-anchor="middle">')
for e in range(-4, 5, 2):
    lab = "1" if e == 0 else f"10{'⁻' if e < 0 else ''}{'⁰¹²³⁴'[abs(e)]}"
    out.append(f'<text x="{lx(10.0 ** e)}" y="{Y0 + 17}">{lab}</text>')
for f in range(4):
    lab = "0" if f == 0 else ("f₀" if f == 1 else f"{f} f₀")
    out.append(f'<text x="{rx(f)}" y="{Y0 + 17}">{lab}</text>')
out.append(f'<text x="{(L0 + L1) // 2}" y="{Y0 + 38}">impedance ratio z₂ / z₁</text>')
out.append(f'<text x="{(R0 + R1) // 2}" y="{Y0 + 38}">frequency</text>')
out.append(f'<text transform="translate(18 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'transmitted fraction of intensity</text>')
out.append(f'<text x="{lx(1)}" y="{ly(1) - 8}" font-size="11">matched: all transmitted</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for t in range(5):
    out.append(f'<text x="{L0 - 7}" y="{ly(t / 4) + 4}">{t / 4:g}</text>')
    out.append(f'<text x="{R0 - 7}" y="{ly(t / 4) + 4}">{t / 4:g}</text>')
out.append(f'<text x="{lx(ra) + 4}" y="{ly(t_direct(1, ra)) - 30}" font-size="11">'
           f'air–water</text>')
out.append(f'<text x="{lx(ra) + 4}" y="{ly(t_direct(1, ra)) - 16}" font-size="11">'
           f'{100 * t_direct(1, ra):.2f} %</text>')
out.append("</g>")
out.append(f'<text x="{lx(rs) - 4}" y="{ly(t_direct(1, rs)) - 26}" font-size="11" '
           f'text-anchor="end">steel–water</text>')
out.append(f'<text x="{lx(rs) - 4}" y="{ly(t_direct(1, rs)) - 12}" font-size="11" '
           f'text-anchor="end">{100 * t_direct(1, rs):.0f} %</text>')
out.append(f'<text x="{R0 + 92}" y="{Y1 - 8}" font-size="11">with λ/4 matching layer</text>')
out.append(f'<text x="{R0 + 92}" y="{Y1 + 8}" font-size="11">steel straight into water</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"air-water T = {t_direct(Z_AIR, Z_WATER):.5f}, steel-water T = {direct:.4f}, "
      f"layer z = {Z_LAYER / 1e6:.2f} MRayl, T(f0) = {t_layer(Z_STEEL, Z_LAYER, Z_WATER, pi / 2):.4f}")
