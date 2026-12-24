"""Differential cross section of 10 keV electrons on a screened carbon nucleus (Z = 6), on a log
scale: Born approximation, Rutherford formula without screening, and exact partial-wave sum.
Used by content/quantum-mechanics/scattering/born-approximation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/scattering/born-screened-coulomb.py
"""
from math import log10, pi, radians, sin, cos
from pathlib import Path

import numpy as np
from scipy.constants import e, epsilon_0, hbar, m_e, physical_constants
from scipy.integrate import solve_ivp
from scipy.special import eval_legendre, spherical_jn, spherical_yn

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 640, 360
X0, X1, Y0, Y1 = 78, 610, 300, 24
LMIN, LMAX = -8, -1                 # powers of ten, nm^2/sr
Z = 6
A = 0.8853 * physical_constants["Bohr radius"][0] * Z ** (-1 / 3)
K = (2 * m_e * 1e4 * e) ** 0.5 / hbar
G = 2 * m_e * Z * e**2 / (4 * pi * epsilon_0) / hbar**2


def born(t, screened=True):
    q = 2 * K * sin(radians(t) / 2)
    return (G / (q * q + (A**-2 if screened else 0))) ** 2 * 1e18


def phase(ell, xm=22.0):
    """Exact phase shift; lengths in units of A."""
    k, g = K * A, G * A
    x0 = max(1e-4, 0.15 * ell / k) if ell > 3 else 1e-4
    s = solve_ivp(lambda x, y: [y[1], (ell * (ell + 1) / x**2 - k * k - g * np.exp(-x) / x) * y[0]],
                  (x0, xm), [1e-10, 1e-10 * (ell + 1) / x0], method="DOP853", rtol=1e-10, atol=1e-30)
    d, z = s.y[1, -1] / s.y[0, -1], k * xm
    j, y = spherical_jn(ell, z), spherical_yn(ell, z)
    dj, dy = k * (j + z * spherical_jn(ell, z, True)), k * (y + z * spherical_yn(ell, z, True))
    return np.arctan((d * z * j - dj) / (d * z * y - dy))


DELTA = [phase(ell) for ell in range(150)]


def exact(t):
    f = sum((2 * n + 1) * np.exp(1j * d) * np.sin(d) * eval_legendre(n, cos(radians(t)))
            for n, d in enumerate(DELTA)) / K
    return abs(f) ** 2 * 1e18


def px(t):
    return X0 + t / 120 * (X1 - X0)


def py(v):
    return Y0 - (log10(v) - LMIN) / (LMAX - LMIN) * (Y0 - Y1)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<g fill="none" stroke="{INK}"><path d="M{X0} {Y1}V{Y0}H{X1}'
     + "".join(f"M{px(t):.1f} {Y0}v4" for t in range(0, 121, 20))
     + "".join(f"M{X0} {py(10.0**n):.1f}h-4" for n in range(LMIN, LMAX + 1)) + '"/>']
ts = [i * 0.5 for i in range(41)] + list(range(22, 121, 2))
o.append(f'<path d="M{"L".join(f"{px(t):.1f} {py(born(t)):.1f}" for t in ts)}" stroke="{RED}" stroke-width="2.2"/>')
tr = [t for t in ts if t >= 3]
o.append(f'<path d="M{"L".join(f"{px(t):.1f} {py(born(t, False)):.1f}" for t in tr)}" stroke="{BLUE}" '
         'stroke-width="1.8" stroke-dasharray="6 4"/></g>')
for t in (0, 2, 4, 7, 10, 15, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120):
    o.append(f'<circle cx="{px(t):.1f}" cy="{py(exact(t)):.1f}" r="3.6" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
for t in range(0, 121, 20):
    o.append(f'<text x="{px(t):.1f}" y="{Y0 + 18}" text-anchor="middle">{t}°</text>')
for n in range(LMIN, LMAX + 1):
    o.append(f'<text x="{X0 - 8}" y="{py(10.0**n) + 4:.1f}" text-anchor="end">10⁻{"⁰¹²³⁴⁵⁶⁷⁸"[-n]}</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 42}" text-anchor="middle">scattering angle θ</text>')
o.append(f'<text transform="translate(20 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">dσ/dΩ (nm²/sr)</text>')
LX, LY = 290, 60
o.append(f'<g fill="none"><path d="M{LX} {LY}h34" stroke="{RED}" stroke-width="2.2"/>'
         f'<path d="M{LX} {LY + 24}h34" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/>'
         f'<circle cx="{LX + 17}" cy="{LY + 48}" r="3.6" stroke="{INK}" stroke-width="1.4"/></g>')
for i, s in enumerate(("Born approximation, screened nucleus", "Rutherford formula, no screening",
                       "exact partial-wave sum, screened nucleus")):
    o.append(f'<text x="{LX + 44}" y="{LY + 4 + 24 * i}">{s}</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
