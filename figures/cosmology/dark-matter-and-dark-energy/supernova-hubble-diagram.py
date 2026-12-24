"""How accelerating expansion shows up in the brightness of distant standard candles.

Left: difference in apparent magnitude between a standard candle in a given model and the same
candle in an empty universe (Omega_m = Omega_Lambda = 0), against redshift. Positive values
mean fainter, i.e. farther. Models: flat with a cosmological constant (Planck 2018,
Omega_Lambda = 0.6847), matter only with low density (Omega_m = 0.3, open) and matter only at
the critical density (Omega_m = 1). Right: deceleration parameter q(z) of the flat model with
a cosmological constant, negative today and positive before the transition redshift z_t.
Luminosity distances are integrated numerically (Simpson's rule).
Used by content/cosmology/dark-matter-and-dark-energy/accelerating-expansion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/dark-matter-and-dark-energy/supernova-hubble-diagram.py
"""
from math import log10, sinh, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 300
OL = 0.6847               # Planck 2018
OM = 1 - OL
# (Omega_m, Omega_Lambda), colour, dash pattern
MODELS = [((OM, OL), RED, ""), ((0.3, 0.0), BLUE, "7 4"), ((1.0, 0.0), GREEN, "2 4")]
Z_MAX, DM_MIN, DM_MAX = 1.5, -0.8, 0.4
ZQ_MAX, Q_MIN, Q_MAX = 2.0, -0.6, 0.6


def e(z, om, ol):
    """H(z) / H0."""
    return sqrt(om * (1 + z) ** 3 + ol + (1 - om - ol) * (1 + z) ** 2)


def d_lum(z, om, ol, n=200):
    """Luminosity distance in units of c / H0."""
    h = z / n
    s = 1 / e(0, om, ol) + 1 / e(z, om, ol)
    s += sum((4 if i % 2 else 2) / e(i * h, om, ol) for i in range(1, n))
    x, ok = s * h / 3, 1 - om - ol
    if ok > 1e-9:                      # open universe: curvature correction
        x = sinh(sqrt(ok) * x) / sqrt(ok)
    return (1 + z) * x


def d_empty(z):
    return z * (1 + z / 2)             # exact for Omega_m = Omega_Lambda = 0


def dmag(z, om, ol):
    return 5 * log10(d_lum(z, om, ol) / d_empty(z))


def q(z):
    om_z = OM * (1 + z) ** 3 / e(z, OM, OL) ** 2
    return om_z / 2 - (1 - om_z)


Z_T = (2 * OL / OM) ** (1 / 3) - 1

X0, X1, Y0, Y1 = 62, 330, 250, 28
U0, U1 = 420, 664


def px(z):
    return X0 + z / Z_MAX * (X1 - X0)


def py(d):
    return Y0 - (d - DM_MIN) / (DM_MAX - DM_MIN) * (Y0 - Y1)


def ux(z):
    return U0 + z / ZQ_MAX * (U1 - U0)


def uy(v):
    return Y0 - (v - Q_MIN) / (Q_MAX - Q_MIN) * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
t = "".join(f"M{px(z / 2):.0f} {Y0}v4" for z in range(4))
t += "".join(f"M{X0} {py(d / 10):.0f}h-4" for d in range(-8, 5, 4))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{t}"/>')
out.append(f'<path d="M{X0} {py(0):.0f}H{X1}" stroke-width="0.8"/>')
t = "".join(f"M{ux(z / 2):.0f} {Y0}v4" for z in range(5))
t += "".join(f"M{U0} {uy(v / 10):.0f}h-4" for v in range(-6, 7, 3))
out.append(f'<path d="M{U0} {Y1}V{Y0}H{U1}{t}"/>')
out.append(f'<path d="M{U0} {uy(0):.0f}H{U1}" stroke-width="0.8"/>')
zs = [0.02 + (Z_MAX - 0.02) * i / 40 for i in range(41)]
for (om, ol), color, dashes in MODELS:
    style = f' stroke-dasharray="{dashes}"' if dashes else ""
    pts = " ".join(f"{px(z):.0f},{py(dmag(z, om, ol)):.0f}" for z in zs)
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{style}/>')
pts = " ".join(f"{ux(z):.0f},{uy(q(z)):.0f}" for z in (ZQ_MAX * i / 40 for i in range(41)))
out.append(f'<polyline points="{pts}" stroke="{RED}" stroke-width="2"/>')
out.append(f'<path d="M{ux(Z_T):.0f} {uy(0):.0f}V{Y0}" stroke="{INK}" stroke-dasharray="3 3"/>')
out.append(f'<path d="M{U0} {uy(0.5):.0f}H{U1}" stroke="{GREEN}" stroke-dasharray="2 4" stroke-width="2"/>')
out.append("</g>")
out.append(f'<circle cx="{ux(0):.0f}" cy="{uy(q(0)):.0f}" r="4" fill="{RED}"/>')
out.append(f'<circle cx="{ux(Z_T):.0f}" cy="{uy(0):.0f}" r="4" fill="{INK}"/>')

out.append('<g text-anchor="middle">')
for z in range(4):
    out.append(f'<text x="{px(z / 2):.0f}" y="{Y0 + 17}">{z / 2:g}</text>')
for z in range(5):
    out.append(f'<text x="{ux(z / 2):.0f}" y="{Y0 + 17}">{z / 2:g}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}">redshift z</text>')
out.append(f'<text x="{(U0 + U1) // 2}" y="{Y0 + 38}">redshift z</text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'magnitude difference (positive: fainter)</text>')
out.append(f'<text transform="translate(378 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'deceleration parameter q</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for d in range(-8, 5, 4):
    out.append(f'<text x="{X0 - 7}" y="{py(d / 10) + 4:.0f}">{d / 10:g}</text>'.replace("-", "−"))
for v in range(-6, 7, 3):
    out.append(f'<text x="{U0 - 7}" y="{uy(v / 10) + 4:.0f}">{v / 10:g}</text>'.replace("-", "−"))
out.append("</g>")
out.append(f'<text x="{px(0.45):.0f}" y="{py(0.27):.0f}" fill="{RED}">with Λ: Ωm = {OM:.2f}, ΩΛ = {OL:.2f}</text>')
out.append(f'<text x="{px(1.0):.0f}" y="{py(-0.39):.0f}" fill="{BLUE}">Ωm = 0.3, no Λ</text>')
out.append(f'<text x="{px(0.35):.0f}" y="{py(-0.56):.0f}" fill="{GREEN}">Ωm = 1, no Λ</text>')
out.append(f'<text x="{px(1.02):.0f}" y="{py(0.09):.0f}">empty universe</text>')
out.append(f'<text x="{ux(0.07):.0f}" y="{uy(q(0)) + 5:.0f}" fill="{RED}">q₀ = −{-q(0):.2f}</text>')
out.append(f'<text x="{ux(Z_T) + 7:.0f}" y="{uy(-0.12):.0f}">z = {Z_T:.2f}</text>')
out.append(f'<text x="{ux(1.05):.0f}" y="{uy(0.5) - 8:.0f}" fill="{GREEN}">matter only: q = ½</text>')
out.append(f'<text x="{ux(0.85):.0f}" y="{uy(-0.3):.0f}">q below 0: accelerating</text>')
out.append(f'<text x="{ux(0.05):.0f}" y="{uy(0.33):.0f}">q above 0: decelerating</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
