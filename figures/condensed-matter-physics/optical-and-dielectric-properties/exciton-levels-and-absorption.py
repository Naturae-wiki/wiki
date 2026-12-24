"""Excitons: energies of an electron-hole pair, and absorption near the gap.

Left: E - Eg = -R/n^2 + hbar^2 K^2 / 2M and the edge of the continuum, for GaAs with R = 4.2 meV, M = 0.267 m_e.
Right: absorption with the electron-hole attraction (Elliott's formula) and without it, sqrt(D), with
D = (hbar w - Eg)/R; both smoothed with a Gaussian of standard deviation 0.07 R.
Used by content/condensed-matter-physics/optical-and-dielectric-properties/excitons.md.

Run: python figures/condensed-matter-physics/optical-and-dielectric-properties/exciton-levels-and-absorption.py
"""
from math import exp, pi, sqrt
from pathlib import Path

W, H, Y0, Y1 = 700, 330, 280, 40
RX, S = 4.2, 0.07
C = 1.054572e-34 ** 2 / (2 * 0.267 * 9.109384e-31) / 1.602177e-22 * 1e16    # meV for K in 1e8 m^-1

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def vtext(x, y, s):
    return text(0, 0, s, extra=f' transform="translate({x} {y}) rotate(-90)"')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def ax(K):
    return 60 + (K + 2.5) / 5 * 270


def ay(E):
    return Y0 - (E + 6) / 15 * (Y0 - Y1)


def bx(d):
    return 405 + (d + 2) / 6 * 280


def by(a):
    return Y0 - a / 14 * (Y0 - Y1)


def gauss(x):
    return exp(-x * x / (2 * S * S)) / (S * sqrt(2 * pi))


def bound(d):
    return sum(4 * pi / n ** 3 * gauss(d + 1 / n ** 2) for n in range(1, 40))


def smooth(f, d):
    """Average of f over the Gaussian; f vanishes below zero."""
    us = [d + S * j / 20 for j in range(-100, 101)]
    return sum(f(u) * gauss(u - d) for u in us if u > 0) * S / 20


def pair(d):
    x = pi / sqrt(d)
    return 2 * pi / (1 - exp(-2 * x))     # = pi exp(x) / sinh(x)


# --- Left: energies against the wave vector of the whole pair ---
Ks = [i / 10 for i in range(-25, 26)]
top = [(ax(K), ay(C * K * K)) for K in Ks]
out.append(f'<polygon points="60,{Y1} ' + " ".join(f"{x:.1f},{y:.1f}" for x, y in top) + f' 330,{Y1}" fill="{INK}" fill-opacity="0.13"/>')
out.append(line(top, INK, 1.5))
out.append(line([(ax(K), ay(C * K * K - RX)) for K in Ks], RED, 2.4))
out.append(line([(ax(K), ay(C * K * K - RX / 4)) for K in Ks], BLUE, 2, "7 3"))
out.append(line([(ax(0.28), Y0), (ax(0.28), Y1)], GREEN, 1.4, "2 3"))
out.append(f'<circle cx="{ax(0.28):.1f}" cy="{ay(-RX + C * 0.28 ** 2):.1f}" r="4" fill="{GREEN}"/>')
out += [text(ax(-0.9), ay(6), "free pairs"), text(ax(1.15), ay(-RX) + 6, "n = 1", RED, "start"),
        text(ax(-0.55), ay(-RX / 4) + 13, "n = 2", BLUE), text(ax(0.28) + 6, ay(6.4), "light", GREEN, "start")]
# --- Right: absorption ---
ds = [-2 + i * 0.025 for i in range(241)]
absorb = [(d, bound(d) + smooth(pair, d)) for d in ds]
peak = max(a for _, a in absorb)
out.append(line([(bx(d), by(min(a, 14.6))) for d, a in absorb if a <= 14.6 and d < -1], RED))
out.append(line([(bx(d), by(a)) for d, a in absorb if a <= 14.6 and d > -1], RED))
out.append(line([(bx(d), by(smooth(sqrt, d))) for d in ds], INK, 1.6, "7 3"))
out += [text(bx(-0.78), by(13.2), f"n = 1 (peak at {peak:.0f})", RED, "start"), text(bx(-0.22), by(9.9), "n = 2", RED),
        text(bx(2.2), by(7.4), "with attraction", RED), text(bx(2.2), by(2.6), "without attraction")]
for f, vals, x0, step in ((ay, range(-4, 9, 4), 60, 1), (by, range(0, 13, 4), 405, 1)):
    out.append(f'<path d="' + "".join(f"M{x0} {f(v):.1f}h-4" for v in vals) + f'" stroke="{INK}"/>')
    out += [text(x0 - 8, f(v) + 4, str(v).replace("-", "−"), anchor="end") for v in vals]
out.append(f'<path d="M60 {Y1}V{Y0}H330M405 {Y1}V{Y0}H685' + "".join(f"M{ax(K):.1f} {Y0}v4" for K in range(-2, 3))
           + "".join(f"M{bx(d):.1f} {Y0}v4" for d in range(-2, 5)) + f'" fill="none" stroke="{INK}"/>')
out += [text(ax(K), Y0 + 18, str(K).replace("-", "−")) for K in range(-2, 3)]
out += [text(bx(d), Y0 + 18, str(d).replace("-", "−")) for d in range(-2, 5)]
out += [text(195, 22, "energy of a pair in GaAs"), text(545, 22, "absorption near the gap"),
        text(195, 318, "wave vector of the pair K (10⁸ m⁻¹)"), text(545, 318, "(photon energy − gap) / R"),
        vtext(18, 160, "energy − gap (meV)"), vtext(374, 160, "absorption (relative)")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
