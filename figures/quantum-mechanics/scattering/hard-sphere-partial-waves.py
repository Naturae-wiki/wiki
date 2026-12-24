"""Hard sphere with kR = 3. Left: cross section of each partial wave against the largest value
allowed by conservation of probability. Right: angular distribution from sums truncated at l = 1, 2
and from the converged sum.
Used by content/quantum-mechanics/scattering/partial-wave-expansion.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/scattering/hard-sphere-partial-waves.py
"""
from math import cos, pi, radians
from pathlib import Path

from scipy.special import eval_legendre, spherical_jn, spherical_yn

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 310
KR = 3.0
Y0, Y1 = 250, 40
XA, XB = 56, 300      # left plot
X0, X1 = 400, 660     # right plot


def kf(ell):
    """k times the partial-wave amplitude: i j / h."""
    j, y = spherical_jn(ell, KR), spherical_yn(ell, KR)
    return 1j * j / (j + 1j * y)


def sigma(ell):
    """In units of pi R^2."""
    return 4 * (2 * ell + 1) * abs(kf(ell)) ** 2 / KR**2


def dcs(t, lmax):
    """In units of R^2 per steradian."""
    c = cos(radians(t))
    return abs(sum((2 * n + 1) * kf(n) * eval_legendre(n, c) for n in range(lmax + 1)) / KR) ** 2


def ly(v):
    return Y0 - v / 4.2 * (Y0 - Y1)


def px(t):
    return X0 + t / 180 * (X1 - X0)


def py(v):
    return Y0 - v / 7 * (Y0 - Y1)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
step = (XB - XA) / 5
for ell in range(5):
    x = XA + step * (ell + 0.5)
    m, s = 4 * (2 * ell + 1) / KR**2, sigma(ell)
    o.append(f'<rect x="{x - 15:.1f}" y="{ly(m):.1f}" width="30" height="{Y0 - ly(m):.1f}" fill="none" '
             f'stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    o.append(f'<rect x="{x - 15:.1f}" y="{ly(s):.1f}" width="30" height="{Y0 - ly(s):.1f}" fill="{RED}"/>')
    o.append(f'<text x="{x:.1f}" y="{Y0 + 17}" text-anchor="middle">{ell}</text>')
o.append(f'<g fill="none" stroke="{INK}"><path d="M{XA} {Y1}V{Y0}H{XB}'
         + "".join(f"M{XA} {ly(v):.1f}h-4" for v in range(5)) + '"/>')
o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{px(t):.1f} {Y0}v4" for t in range(0, 181, 45))
         + "".join(f"M{X0} {py(v):.1f}h-4" for v in range(0, 8)) + '"/>')
for lmax, c, d, w in ((1, GREEN, "2 3", 2), (2, BLUE, "7 4", 1.8), (9, RED, "", 2.3)):
    path = "M" + "L".join(f"{px(t):.1f} {py(dcs(t, lmax)):.1f}" for t in range(0, 181, 4))
    o.append(f'<path d="{path}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + "/>")
o.append("</g>")
for v in range(5):
    o.append(f'<text x="{XA - 8}" y="{ly(v) + 4:.1f}" text-anchor="end">{v}</text>')
for v in range(0, 8):
    o.append(f'<text x="{X0 - 8}" y="{py(v) + 4:.1f}" text-anchor="end">{v}</text>')
for t in range(0, 181, 45):
    o.append(f'<text x="{px(t):.1f}" y="{Y0 + 17}" text-anchor="middle">{t}°</text>')
o.append(f'<text x="{(XA + XB) / 2}" y="{Y0 + 39}" text-anchor="middle">angular momentum ℓ</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 39}" text-anchor="middle">scattering angle θ</text>')
o.append(f'<text transform="translate(18 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
         f'σ of each wave / πR²</text>')
o.append(f'<text transform="translate(366 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
         f'(dσ/dΩ) / R²</text>')
o.append(f'<rect x="66" y="42" width="14" height="10" fill="none" stroke="{BLUE}" stroke-dasharray="4 3"/>'
         f'<text x="86" y="51">largest possible</text>'
         f'<rect x="66" y="62" width="14" height="10" fill="{RED}"/><text x="86" y="71">hard sphere</text>')
for i, (s, c, d) in enumerate((("all waves", RED, ""), ("up to ℓ = 2", BLUE, "7 4"), ("up to ℓ = 1", GREEN, "2 3"))):
    y = 56 + 21 * i
    o.append(f'<path d="M520 {y}h32" stroke="{c}" stroke-width="2"' + (f' stroke-dasharray="{d}"' if d else "")
             + f'/><text x="560" y="{y + 4}">{s}</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
if __name__ == "__main__":
    print([round(sigma(n), 4) for n in range(6)], sum(sigma(n) for n in range(12)))
