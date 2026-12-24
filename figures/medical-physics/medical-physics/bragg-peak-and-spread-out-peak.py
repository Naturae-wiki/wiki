"""Depth dose of a photon beam and a proton beam, and a spread-out Bragg peak.

Left: 10 MV photons in the primary-only model (mu = 0.0397 /cm, 100 cm source distance, maximum at
2.3 cm, build-up drawn schematically) and 150 MeV protons in water. Proton curve: dose ~ (R - x)^(1/p - 1)
from the power law R = 0.002593 E^1.738, convolved with a Gaussian of 1.07 % of the range (Bohr
straggling). Nuclear reactions and sideways scattering are left out.
Right: twenty-one such peaks with ranges 10 to 15 cm, weights fitted (non-negative) for a flat dose.
Used by content/medical-physics/medical-physics/hadron-therapy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/medical-physics/medical-physics/bragg-peak-and-spread-out-peak.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 330
P = 1.738
DX = 0.01
x = np.arange(0, 20 + DX / 2, DX)


def bragg(R):
    """Bragg curve per unit fluence, bin-averaged so that the end-point singularity is integrated."""
    edge = np.arange(-2, 20 + DX, DX)
    residual = np.clip(R - edge, 0, None) ** (1 / P)          # residual energy
    dose = -np.diff(residual) / DX
    s = 0.0107 * R
    u = np.arange(-round(5 * s / DX), round(5 * s / DX) + 1) * DX
    g = np.exp(-u * u / (2 * s * s))
    d = np.convolve(dose, g / g.sum(), "same")
    mid = edge[:-1] + DX / 2
    return np.interp(x, mid, d)


proton = bragg(15.77)
print("entrance/peak", proton[0] / proton.max(), "peak at", x[proton.argmax()])
proton = 100 * proton / proton.max()
MU, F, DM = 0.0397, 100, 2.3
photon = np.where(x >= DM, 100 * np.exp(-MU * (x - DM)) * ((F + DM) / (F + x)) ** 2,
                  30 + 70 * (1 - np.clip(1 - x / DM, 0, 1) ** 2.5))
print("photon at 10, 15, 20 cm", photon[[1000, 1500, 2000]], "proton at 10, 17 cm", proton[[1000, 1700]])

ranges = np.linspace(10.1, 15.1, 21)
A = np.array([bragg(r) for r in ranges])
zone = (x >= 10) & (x <= 14.9)
w = np.ones(21)
for _ in range(20000):                                       # multiplicative updates keep w >= 0
    w *= (A[:, zone] @ np.ones(zone.sum())) / (A[:, zone] @ (w @ A[:, zone]))
sobp = w @ A
print("plateau min, max", sobp[zone].min(), sobp[zone].max(), "entrance", sobp[0], "at 16 cm", sobp[1600])
print("weights", np.round(w / w.max(), 3))

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(tx, ty, s, anchor="middle", extra=""):
    out.append(f'<text x="{tx}" y="{ty}" text-anchor="{anchor}"{extra}>{s}</text>')


Y0, YS = 280, 2.1


def axes(x0, title):
    text(x0 + 140, 20, title, extra=' font-weight="bold"')
    out.append(f'<path d="M{x0} 48V{Y0}H{x0 + 280}" fill="none" stroke="{INK}"/>')
    for v in (0, 5, 10, 15, 20):
        out.append(f'<path d="M{x0 + 14 * v} {Y0}v4" stroke="{INK}"/>')
        text(x0 + 14 * v, Y0 + 17, v, extra=' font-size="11"')
    for v in (0, 50, 100):
        out.append(f'<path d="M{x0} {Y0 - 2.1 * v:.0f}h-4" stroke="{INK}"/>')
        text(x0 - 7, round(Y0 - YS * v) + 4, v, "end", ' font-size="11"')
    text(x0 + 140, Y0 + 36, "depth in water (cm)")


def curve(x0, y, col, width=2.2, dash=""):
    pts = []
    for i in range(0, len(x), 5):
        q = (round(x0 + 14 * x[i]), round(Y0 - YS * y[i]))
        # keep a point after 7 px across or 5 px up or down: smoother than every integer step
        if not pts or q[0] - pts[-1][0] >= 7 or abs(q[1] - pts[-1][1]) >= 5 or i + 5 >= len(x):
            pts.append(q)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{col}" '
               f'stroke-width="{width}"{d}/>')


text(12, 40, "dose (% of maximum)", "start", ' font-size="11"')
axes(44, "one beam of each kind")
curve(44, photon, BLUE, dash="7 4")
curve(44, proton, RED)
text(112, 92, "photons, 10 MV", "start", f' fill="{BLUE}"')
text(64, 230, "protons, 150 MeV", "start", f' fill="{RED}"')

X1 = 386
out.append(f'<rect x="{X1 + 140}" y="70" width="70" height="{Y0 - 70}" fill="{OCHRE}" fill-opacity=".16"/>')
text(X1 + 175, 52, "target", extra=f' fill="{OCHRE}"')
axes(X1, "many ranges added")
for r in range(0, 21, 4):
    curve(X1, 100 * w[r] * A[r], GREEN, 1)
curve(X1, 100 * sobp, RED)
text(X1 + 20, 110, "sum", "start", f' fill="{RED}"')
text(X1 + 12, 262, "single ranges", "start", f' fill="{GREEN}" font-size="11"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
