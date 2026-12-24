"""Neutron-proton spin-triplet scattering in a square well (R = 2.1 fm, depth fixed by the deuteron
binding energy). Left: radial function u at 10 MeV with and without the well, showing the shift.
Right: phase shifts for l = 0 and l = 1 against the centre-of-mass energy.
Used by content/quantum-mechanics/scattering/phase-shifts.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/scattering/square-well-phase-shift.py
"""
from math import atan2, cos, pi, sin, sqrt, tan
from pathlib import Path

from scipy.constants import e, hbar, m_n, m_p
from scipy.optimize import brentq
from scipy.special import spherical_jn, spherical_yn

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 310
C = hbar**2 / (2 * m_n * m_p / (m_n + m_p)) / e / 1e6 * 1e30   # hbar^2 / 2 mu in MeV fm^2
R, BIND = 2.1, 2.2246


def bound(v):
    q = sqrt((v - BIND) / C)
    return q / tan(q * R) + sqrt(BIND / C)


V0 = brentq(bound, BIND + C * (pi / 2 / R) ** 2 + 1e-6, BIND + C * (pi / R) ** 2 - 1e-6)


def delta0(en):
    """s-wave phase shift, continuous, equal to pi at zero energy (one bound state)."""
    k, q = sqrt(en / C), sqrt((en + V0) / C)
    phase = atan2(k * sin(q * R), q * cos(q * R))   # phase of u at r = R, modulo 2 pi
    d = phase - k * R
    while d < 0:
        d += pi
    return d


def delta1(en):
    k, q = sqrt(en / C), sqrt((en + V0) / C)
    x, y = k * R, q * R
    ld = q * spherical_jn(1, y, True) / spherical_jn(1, y)
    num = k * spherical_jn(1, x, True) - ld * spherical_jn(1, x)
    den = k * spherical_yn(1, x, True) - ld * spherical_yn(1, x)
    return atan2(num / den, 1)


Y0, Y1 = 252, 34
XA, XB, RMAX = 40, 310, 14.0
X0, X1, EMAX = 412, 655, 50.0


def rx(r):
    return XA + r / RMAX * (XB - XA)


def uy(u):
    return (Y0 + Y1) / 2 - u * 82


def px(en):
    return X0 + en / EMAX * (X1 - X0)


def py(d):
    return Y0 - (d * 180 / pi) / 190 * (Y0 - Y1)


def path(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


E1 = 10.0
k, q, d = sqrt(E1 / C), sqrt((E1 + V0) / C), delta0(E1)
amp = sin(k * R + d) / sin(q * R)
rs = [i * 0.2 for i in range(71)]
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
o.append(f'<rect x="{XA}" y="{Y1}" width="{rx(R) - XA:.1f}" height="{Y0 - Y1}" fill="#e9e4da"/>')
o.append(f'<g fill="none" stroke="{INK}"><path d="M{XA} {Y1}V{Y0}H{XB}'
         + "".join(f"M{rx(r):.1f} {Y0}v4" for r in range(0, 15, 2)) + '"/>'
         f'<path d="M{XA} {uy(0)}H{XB}" stroke-dasharray="1 3"/>')
o.append(f'<path d="{path((rx(r), uy(sin(k * r))) for r in rs)}" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/>')
o.append(f'<path d="{path((rx(r), uy(amp * sin(q * r) if r < R else sin(k * r + d))) for r in rs)}" stroke="{RED}" stroke-width="2.2"/>')
z0, z1 = 2 * pi / k, (2 * pi - d) / k      # corresponding zeros
o.append(f'<path d="M{rx(z0):.1f} {uy(0)}V{uy(-0.62):.1f}M{rx(z1):.1f} {uy(0)}V{uy(-0.62):.1f}" stroke-dasharray="2 2"/>'
         f'<path d="M{rx(z0):.1f} {uy(-0.6):.1f}H{rx(z1):.1f}m6 -3l-6 3l6 3"/></g>')
for r in range(0, 15, 2):
    o.append(f'<text x="{rx(r):.1f}" y="{Y0 + 17}" text-anchor="middle">{r}</text>')
o.append(f'<text x="{(XA + XB) / 2}" y="{Y0 + 39}" text-anchor="middle">distance r (fm)</text>')
o.append(f'<text transform="translate(24 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">radial function u(r)</text>')
o.append(f'<path d="M50 20h28" stroke="{RED}" stroke-width="2.2"/><text x="84" y="24">with the well</text>'
         f'<path d="M188 20h28" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/><text x="222" y="24">free</text>')
MID = (rx(z0) + rx(z1)) / 2
o.append(f'<rect x="{MID - 29:.1f}" y="{uy(-0.6) + 5:.1f}" width="58" height="16" fill="#fff"/>')
o.append(f'<text x="{MID:.1f}" y="{uy(-0.6) + 17:.1f}" text-anchor="middle">shift δ₀/k</text>')
# right
o.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {Y1}V{Y0}H{X1}'
         + "".join(f"M{px(v):.1f} {Y0}v4" for v in range(0, 51, 10))
         + "".join(f"M{X0} {py(a * pi / 180):.1f}h-4" for a in range(0, 181, 45)) + '"/>'
         f'<path d="M{X0} {py(pi / 2):.1f}H{X1}" stroke-dasharray="1 3"/>')
es = [0.001, 0.02, 0.05, 0.1, 0.2, 0.35, 0.5, 0.8, 1.2, 1.7, 2.3, 3, 4, 5, 6.5, 8] + list(range(10, 51, 2))
o.append(f'<path d="{path((px(v), py(delta0(v))) for v in es)}" stroke="{RED}" stroke-width="2.2"/>')
o.append(f'<path d="{path((px(v), py(delta1(v))) for v in es)}" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/></g>')
o.append(f'<circle cx="{px(10):.1f}" cy="{py(delta0(10)):.1f}" r="4" fill="{RED}"/>')
for v in range(0, 51, 10):
    o.append(f'<text x="{px(v):.1f}" y="{Y0 + 17}" text-anchor="middle">{v}</text>')
for a in range(0, 181, 45):
    o.append(f'<text x="{X0 - 8}" y="{py(a * pi / 180) + 4:.1f}" text-anchor="end">{a}°</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 39}" text-anchor="middle">centre-of-mass energy E (MeV)</text>')
o.append(f'<text transform="translate(362 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">phase shift</text>')
o.append(f'<text x="{px(12):.1f}" y="{py(pi / 2) - 14:.1f}" fill="{RED}">δ₀ (ℓ = 0); dot: left panel</text>')
o.append(f'<text x="{px(24):.1f}" y="{py(delta1(35)) + 28:.1f}" fill="{BLUE}">δ₁ (ℓ = 1)</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
if __name__ == "__main__":
    print("V0", V0, "C", C)
    for v in (0.001, 0.1, 1, 2, 5, 10, 20, 30, 50, 200, 2000, 1e5):
        kk = sqrt(v / C)
        s0, s1 = (4 * pi / kk**2 * n * sin(x) ** 2 / 100 for n, x in ((1, delta0(v)), (3, delta1(v))))
        print(v, "k", kk, "d0", delta0(v) * 180 / pi, "d1", delta1(v) * 180 / pi, "a?", -tan(delta0(v)) / kk, "sig", s0, s1)
