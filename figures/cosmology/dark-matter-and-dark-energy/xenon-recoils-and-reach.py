"""Recoil spectra of dark matter particles in xenon, and the cross-section a xenon detector can reach.

Left: rate of nuclear recoils per tonne, year and keV for three particle masses, spin-independent
scattering with 1e-47 cm^2 per nucleon, Helm form factor and the standard halo (0.3 GeV/cm^3,
v0 = 238, Earth 254, escape 544 km/s). Right: cross-section that would give 2.3 expected events in
4.2 tonne-years with recoils of 5 to 60 keV, against mass, for an ideal detector without background,
compared with the best limit of LZ (2.2e-48 cm^2 at 40 GeV, arXiv:2410.17036).
Used by content/cosmology/dark-matter-and-dark-energy/dark-matter-searches.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/dark-matter-and-dark-energy/xenon-recoils-and-reach.py
"""
from math import cos, erf, exp, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 330
C, GEV, YEAR = 2.99792458e10, 1.78266192e-24, 3.15576e7  # cm/s, grams, seconds
A, M_P, M_N = 131.3, 0.938272, 131.3 * 0.9315            # xenon; masses in GeV
V0, VE, VESC, RHO = 238e5, 254e5, 544e5, 0.3             # cm/s, GeV/cm^3


def mean_inverse_speed(vmin):
    """Mean of 1/v over particles faster than vmin: Maxwell distribution cut at the escape speed."""
    x, y, z = vmin / V0, VE / V0, VESC / V0
    tail = exp(-z * z) / sqrt(pi)
    norm = 2 * (erf(z) - 2 * z * tail) * V0 * y
    if x < z - y:
        return (erf(x + y) - erf(x - y) - 4 * y * tail) / norm
    return (erf(z) - erf(x - y) - 2 * (y + z - x) * tail) / norm if x < z + y else 0.0


def form_factor2(e):
    """Helm form factor squared for a recoil of e keV."""
    q = sqrt(2 * M_N * e * 1e-6) / 0.19732698  # 1/fm
    c = 1.23 * A ** (1 / 3) - 0.6
    u = q * sqrt(c * c + 7 / 3 * pi ** 2 * 0.52 ** 2 - 5 * 0.9 ** 2)
    return (3 * (sin(u) - u * cos(u)) / u ** 3) ** 2 * exp(-(0.9 * q) ** 2)


def rate(e, m, sigma):
    """Recoils per tonne, year and keV at recoil energy e (keV) for mass m (GeV), sigma in cm^2."""
    mu, mu_p = m * M_N / (m + M_N), m * M_P / (m + M_P)
    s0 = sigma * A * A * (mu / mu_p) ** 2
    vmin = sqrt(M_N * e * 1e-6 / 2) / mu * C
    per_gram = RHO * s0 * form_factor2(e) * mean_inverse_speed(vmin) * C * C / (2 * m * mu * mu * GEV)
    return per_gram * 1e6 * YEAR * 1e-6


def reach(m):
    """Cross-section giving 2.3 events in 4.2 tonne-years between 5 and 60 keV."""
    events = 4.2 * sum(rate(5.25 + 0.5 * i, m, 1e-48) for i in range(110)) * 0.5
    return 2.3e-48 / events if events else float("inf")


def text(x, y, s, anchor="start", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def power(x, y, n):
    """The label 10^n ending at x."""
    e = str(n).replace("-", "−")
    text(x - 7 * len(e), y, "10", "end")
    out.append(f'<text x="{x - 7 * len(e):.0f}" y="{y - 5:.0f}" font-size="11">{e}</text>')


def curve(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2.3"{d}/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
T, B = 40, 272

# Left: spectra
L, R = 58, 318
px = lambda e: L + e / 60 * (R - L)
py = lambda v: B - (log10(v) + 4) / 5 * (B - T)
text(6, 18, "(a) recoils per tonne, year and keV")
d = f"M{L} {T}V{B}H{R}" + "".join(f"M{px(e):.0f} {B}v4" for e in range(0, 61, 10))
d += "".join(f"M{L} {py(10.0 ** k):.1f}h-4" for k in range(-4, 2))
out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
for e in range(0, 61, 20):
    text(px(e), B + 18, e, "middle")
for k in range(-4, 2):
    power(L - 7, py(10.0 ** k) + 5, k)
text((L + R) / 2, B + 38, "recoil energy, keV", "middle")
for m, color, dash in ((10, RED, "2 4"), (40, BLUE, ""), (1000, GREEN, "9 5")):
    pts = [(e / 2, rate(e / 2, m, 1e-47)) for e in range(1, 121)]
    curve([(px(e), py(v)) for e, v in pts if v > 1e-4], color, dash)
text(px(9.8), py(3.2e-4), "10 GeV", color=RED)
text(px(22), py(0.16), "40 GeV", color=BLUE)
text(px(31), py(1.1e-3), "1000 GeV", "end", GREEN)

# Right: reach
L, R = 412, 668
qx = lambda m: L + (log10(m) - 0.7) / 3.3 * (R - L)
qy = lambda s: B - (log10(s) + 48.5) / 4.5 * (B - T)
text(350, 18, "(b) smallest visible cross-section, cm²")
d = f"M{L} {T}V{B}H{R}" + "".join(f"M{qx(10 ** k):.0f} {B}v4" for k in (1, 2, 3, 4))
d += "".join(f"M{L} {qy(10.0 ** k):.1f}h-4" for k in range(-48, -43))
out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
for k in (1, 2, 3, 4):
    text(qx(10 ** k) - (10 if k == 4 else 0), B + 18, f"{10 ** k}", "middle")
for k in range(-48, -43):
    power(L - 7, qy(10.0 ** k) + 5, k)
text((L + R) / 2, B + 38, "particle mass, GeV", "middle")
pts = [(10 ** (0.8 + 0.04 * i),) for i in range(81)]
curve([(qx(m), qy(reach(m))) for (m,) in pts if reach(m) < 1e-44], INK)
out.append(f'<path d="M{qx(40):.1f} {qy(2.2e-48) - 7:.1f}l6 7l-6 7l-6 -7z" fill="{RED}"/>')
text(qx(40) + 10, qy(2.2e-48) + 17, "LZ, 40 GeV", color=RED)
text(qx(9) + 8, T + 30, "slow recoils:")
text(qx(9) + 8, T + 47, "below threshold")
text(R - 4, qy(8e-46), "few particles", "end")
out.append("</svg>")
print("reach at 40 GeV", reach(40))
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
