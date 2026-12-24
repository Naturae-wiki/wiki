"""Neutrino decoupling: rate against expansion, and the photon heating that follows.

Left: the weak-interaction rate Gamma = G_F^2 (kT)^5 / hbar (order-of-magnitude estimate) and the
expansion rate H of a radiation gas with g* = 10.75, against temperature, on logarithmic axes.
They cross near 1.5 MeV. Right: the ratio T_photon / T_neutrino as the universe cools, from
conservation of the entropy of the photon-electron-positron gas, with the e+e- entropy integrated
numerically; it rises from 1 to (11/4)^(1/3) = 1.401.
Used by content/cosmology/thermal-history/neutrino-decoupling.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/thermal-history/neutrino-decoupling-rates.py
"""
from math import exp, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330
HBAR, C, G, MEV = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-13
GF = 1.1663788e-11  # Fermi constant over (hbar c)^3, in MeV^-2
ME = 0.51099895     # electron rest energy, MeV


def expansion(t):
    """Expansion rate in 1/s at temperature t (MeV), with g* = 10.75."""
    u = 10.75 * pi**2 / 30 * (t * MEV) ** 4 / (HBAR * C) ** 3
    return sqrt(8 * pi * G * u / (3 * C**2))


def weak(t):
    """Weak rate estimate in 1/s at temperature t (MeV)."""
    return GF**2 * t**5 * MEV / HBAR


def entropy(t):
    """Entropy density of photons and e+e- pairs, divided by T^3 (units of k/(hbar c)^3)."""
    x, n, top = ME / t, 2000, 40.0
    dy, total = top / n, 0.0
    for i in range(1, n):
        y = i * dy
        e = sqrt(y * y + x * x)
        if e < 200:
            total += y * y * (e + y * y / (3 * e)) / (exp(e) + 1)
    return 4 * pi**2 / 45 + 4 / (2 * pi**2) * total * dy


def ratio(t):
    """T_photon / T_neutrino at photon temperature t (MeV)."""
    return (entropy(1e4) / entropy(t)) ** (1 / 3)


T0, T1 = log10(0.3), 1.0           # left plot: log10 of temperature
R0, R1 = -3.0, 5.0                 # left plot: log10 of rate
Y0, Y1 = 270, 30
S0, S1 = 1.0, -2.0                 # right plot: log10 T, falling to the right (time runs right)


def px(t):
    return 62 + (T1 - log10(t)) / (T1 - T0) * 250


def py(rate):
    return Y0 - (log10(rate) - R0) / (R1 - R0) * (Y0 - Y1)


def qx(t):
    return 410 + (S0 - log10(t)) / (S0 - S1) * 250


def qy(r):
    return Y0 - (r - 0.95) / 0.55 * (Y0 - Y1)


SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M62 {Y1}V{Y0}H312M410 {Y1}V{Y0}H660"/>']
ticks = "".join(f"M{px(t):.1f} {Y0}v5" for t in (10, 3, 1, 0.3))
ticks += "".join(f"M62 {py(10.0**e):.1f}h-5" for e in (-2, 0, 2, 4))
ticks += "".join(f"M{qx(t):.1f} {Y0}v5" for t in (10, 1, 0.1, 0.01))
ticks += "".join(f"M410 {qy(r):.1f}h-5" for r in (1, 1.1, 1.2, 1.3, 1.4))
out.append(f'<path d="{ticks}"/>')
ts = [10, 0.35]  # straight lines on these axes
for f, col, dash in ((weak, RED, ""), (expansion, BLUE, ' stroke-dasharray="7 4"')):
    pts = " ".join(f"{px(t):.1f},{py(f(t)):.1f}" for t in ts)
    out.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="2.2"{dash}/>')
td = (expansion(1) / weak(1)) ** (1 / 3)
out.append(f'<path d="M{px(td):.1f} {py(weak(td)):.1f}V{Y0}" stroke-dasharray="2 3"/>')
ss = [10 ** (S0 - i * (S0 - S1) / 60) for i in range(61)]
out.append('<polyline points="' + " ".join(f"{qx(t):.1f},{qy(ratio(t)):.1f}" for t in ss)
           + f'" stroke="{RED}" stroke-width="2.2"/>')
lim = (11 / 4) ** (1 / 3)
out.append(f'<path d="M410 {qy(lim):.1f}H660" stroke-dasharray="4 4"/>')
out.append(f'<path d="M{qx(ME):.1f} {Y0}V{qy(1.24):.1f}" stroke-dasharray="2 3"/>')
out.append("</g>")
out.append(f'<circle cx="{px(td):.1f}" cy="{py(weak(td)):.1f}" r="4.5"/>')
out.append('<g text-anchor="middle">')
for t in (10, 3, 1, 0.3):
    out.append(f'<text x="{px(t):.1f}" y="{Y0 + 20}">{t}</text>')
for t in (10, 1, 0.1, 0.01):
    out.append(f'<text x="{qx(t):.1f}" y="{Y0 + 20}">{t}</text>')
lab = "photon kT (MeV), time runs right"
out.append(f'<text x="187" y="{Y0 + 44}">{lab}</text><text x="535" y="{Y0 + 44}">{lab}</text>')
out.append(f'<text transform="translate(16 150) rotate(-90)">rate (s⁻¹)</text>')
out.append(f'<text transform="translate(364 150) rotate(-90)">photon T / neutrino T'
           "</text></g>")
out.append('<g text-anchor="end">')
for e in (-2, 0, 2, 4):
    out.append(f'<text x="53" y="{py(10.0**e) + 5:.1f}">10{str(e).translate(SUP)}</text>')
for r in (1, 1.1, 1.2, 1.3, 1.4):
    out.append(f'<text x="401" y="{qy(r) + 5:.1f}">{r:.1f}</text>')
out.append("</g>")
out.append(f'<text x="{px(6.0):.0f}" y="{py(weak(6.0)) - 8:.0f}" fill="{RED}">weak rate Γ</text>')
out.append(f'<text x="{px(8.5):.0f}" y="{py(expansion(8.5)) + 52:.0f}" fill="{BLUE}">expansion H</text>')
out.append(f'<text x="{px(td) + 9:.0f}" y="{py(weak(td)) - 6:.0f}">Γ = H</text>')
out.append(f'<text x="{px(td) + 6:.0f}" y="{Y0 - 8}">{td:.1f} MeV</text>')
out.append(f'<text x="418" y="{qy(lim) - 8:.0f}">cube root of 11/4 = {lim:.3f}</text>')
out.append(f'<text x="{qx(ME) - 6:.0f}" y="{qy(1.2):.0f}" text-anchor="end">electron</text>')
out.append(f'<text x="{qx(ME) - 6:.0f}" y="{qy(1.2) + 17:.0f}" text-anchor="end">rest energy</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
