"""Thermal conductivity of a crystal with the parameters of silicon, relaxation-time model.

One Debye branch (three polarizations) of speed v = 5883 m/s and cut-off 512 K. Scattering rates add:
boundary v/D, isotopes A w^4 (A computed from the isotope abundances), umklapp B w^2 T exp(-theta/3T),
with B fixed by kappa = 148 W/(m K) at 300 K. Left: kappa(T) for a rod of 5 mm, one of 0.5 mm, and a
5 mm rod without isotopes. Right: scattering rates of the three mechanisms against T, for the phonons
of energy 3 k_B T.
Used by content/condensed-matter-physics/lattice-dynamics/lattice-thermal-conductivity.md.

Run: python figures/condensed-matter-physics/lattice-dynamics/silicon-thermal-conductivity-model.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import hbar, k as kB
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 330, 272, 30
V, THETA = 5883.0, 511.9                              # m/s, K
N_AT = 8 / 0.5431e-9 ** 3                             # atoms per m^3
M = np.array([27.976927, 28.976495, 29.973770])       # masses of the stable isotopes, u
X = np.array([0.92223, 0.04685, 0.03092])             # their abundances
GAMMA = (X * (1 - M / (X * M).sum()) ** 2).sum()
A = GAMMA / N_AT / (4 * np.pi * V ** 3)               # s^3
U = (np.arange(3000) + 0.5) / 3000


def rates(w, T, D, a, b):
    return V / D, a * w ** 4, b * w * w * T * np.exp(-THETA / 3 / T)


def kappa(T, D, a, b):
    """Conductivity in W/(m K)."""
    top = min(THETA / T, 40)
    x = U * top
    f = x ** 4 * np.exp(x) / np.expm1(x) ** 2 / sum(rates(x * kB * T / hbar, T, D, a, b))
    return kB / (2 * np.pi ** 2 * V) * (kB * T / hbar) ** 3 * f.mean() * top


B = 10 ** brentq(lambda s: kappa(300, 5e-3, A, 10 ** s) - 148, -22, -17)


def px(T, x0=56):
    return x0 + np.log10(T / 2) / np.log10(300) * 262


def py(v, lo, hi):
    return Y0 - (np.log10(v) - lo) / (hi - lo) * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(xs, ys, color, dash=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys) if Y1 <= y <= Y0)
    return (f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"'
            + (f' stroke-dasharray="{dash}"/>' if dash else "/>"))


Ts = np.geomspace(2, 600, 60)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for D, a, color, dash in ((5e-3, 0, GREEN, "2 4"), (0.5e-3, A, RED, "7 4"), (5e-3, A, BLUE, "")):
    out.append(line(px(Ts), py(np.array([kappa(T, D, a, B) for T in Ts]), 0, 5), color, dash))
w3 = 3 * kB * Ts / hbar
w3 = np.where(w3 < kB * THETA / hbar, w3, np.nan)
ok = ~np.isnan(w3)
for r, color, dash in zip(rates(w3[ok], Ts[ok], 5e-3, A, B), (INK, RED, BLUE), ("7 4", "2 4", "")):
    out.append(line(px(Ts[ok], 422), py(np.broadcast_to(r, ok.sum()), 4, 12), color, dash))
for x0, lo, hi in ((56, 0, 5), (422, 4, 12)):
    path = f"M{x0} {Y1}V{Y0}H{px(600, x0):.1f}"
    for T in (2, 5, 10, 20, 50, 100, 200, 500):
        path += f"M{px(T, x0):.1f} {Y0}v4"
        out.append(text(px(T, x0), Y0 + 17, T))
    for e in range(lo, hi + 1, 1 if hi == 5 else 2):
        path += f"M{x0} {py(10.0 ** e, lo, hi):.1f}h-4"
        label = f'10<tspan dy="-4" font-size="9">{e}</tspan>'
        out.append(f'<text x="{x0 - 27}" y="{py(10.0 ** e, lo, hi) + 4:.1f}">{label}</text>')
    out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')
    out.append(text(x0 + 131, Y0 + 38, "temperature (K)"))
for x, s in ((14, "conductivity κ (W/(m·K))"), (380, "scattering rate (1/s)")):
    out.append(text(0, 0, s, extra=f' transform="translate({x} {(Y0 + Y1) / 2:.0f}) rotate(-90)"'))
out.append(text(px(36), py(2.6e4, 0, 5), "no isotopes, 5 mm", GREEN, "start"))
out.append(text(px(7.5), py(3.5e3, 0, 5), "5 mm", BLUE, "end"))
out.append(text(px(11), py(190, 0, 5), "0.5 mm", RED, "start"))
out.append(text(px(60, 422), py(2.2e6, 4, 12), "surface"))
out.append(text(px(26, 422), py(4e7, 4, 12), "isotopes", RED, "end"))
out.append(text(px(75, 422), py(1.2e8, 4, 12), "umklapp", BLUE, "start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
