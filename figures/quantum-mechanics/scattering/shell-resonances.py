"""Neutron (l = 0) scattered by a repulsive delta shell, V = lam * delta(r - R), R = 5 fm, on a
fixed target; dimensionless strength g = 2 m lam R / hbar^2 = 20.
Left: exact phase shift against energy, compared with that of a hard sphere, -kR.
Right: exact cross section near the first resonance and the Breit-Wigner form built from the
pole of S_0 and a constant background phase, with the largest value 4 pi / k^2 allowed by unitarity.
Used by content/quantum-mechanics/scattering/scattering-resonances.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/scattering/shell-resonances.py
"""
from cmath import exp as cexp, sin as csin
from math import atan2, cos, pi, sin, sqrt
from pathlib import Path

from scipy.constants import e, hbar, m_n

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 310
C = hbar**2 / (2 * m_n) / e / 1e6 * 1e30      # hbar^2 / 2m in MeV fm^2
R, G = 5.0, 20.0


def delta(en):
    """Phase shift between -pi and 0, equal to 0 at zero energy (modulo pi beyond)."""
    x = sqrt(en / C) * R
    d = atan2(x * sin(x), x * cos(x) + G * sin(x)) - x
    while d < -pi:
        d += pi
    while d > 0:
        d -= pi
    return d


def pole(n):
    """Complex energy at which S_0 has the pole of the n-th resonance (Newton iteration)."""
    def jost(x):
        return 1 + G * cexp(1j * x) * csin(x) / x
    x = n * pi * (1 - 1 / G) - 0.05j
    for _ in range(80):
        x -= jost(x) * 2e-6 / (jost(x + 1e-6) - jost(x - 1e-6))
    return C * (x / R) ** 2


def sigma(en):
    return 4 * pi * C / en * sin(delta(en)) ** 2 / 100           # barn


P1 = pole(1)
ER, GAM = P1.real, -2 * P1.imag


BG = delta(ER) - pi / 2                       # smooth part of the phase at the resonance


def breit_wigner(en):
    """Resonant phase from the pole plus the constant background BG."""
    return 4 * pi * C / en * sin(BG + atan2(GAM / 2, ER - en)) ** 2 / 100


Y0, Y1 = 252, 34
XA, XB, EM = 66, 320, 40.0
X0, X1, EA, EB, SM = 416, 662, 6.4, 8.4, 0.42


def ax(en):
    return XA + en / EM * (XB - XA)


def ay(d):
    return Y1 - d * 180 / pi / 190 * (Y0 - Y1)


def bx(en):
    return X0 + (en - EA) / (EB - EA) * (X1 - X0)


def by(s):
    return Y0 - s / SM * (Y0 - Y1)


def path(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    o.append(f'<g fill="none" stroke="{INK}"><path d="M{XA} {Y1}V{Y0}H{XB}'
             + "".join(f"M{ax(v):.1f} {Y0}v4" for v in range(0, 41, 10))
             + "".join(f"M{XA} {ay(-a * pi / 180):.1f}h-4" for a in (0, 45, 90, 135, 180)) + '"/>'
             f'<path d="M{XA} {ay(-pi / 2):.1f}H{XB}" stroke-dasharray="1 3"/>')
    es = [0.01, 0.1, 0.3, 0.7, 1.2, 2, 3, 4, 5, 6, 6.6] + [6.8 + 0.05 * i for i in range(29)]
    es += [8.4 + 0.6 * i for i in range(30)] + [26.4 + 0.25 * i for i in range(30)] + [34, 35, 36, 38, 40]
    hard = [v for v in es if sqrt(v / C) * R < pi]
    o.append(f'<path d="{path((ax(v), ay(-sqrt(v / C) * R)) for v in hard)}" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/>')
    seg, last = [], None                      # break the line where the phase is wrapped
    for v in es:
        d = delta(v)
        if last is not None and abs(d - last) > 2.6:
            o.append(f'<path d="{path(seg)}" stroke="{RED}" stroke-width="2.2"/>')
            seg = []
        seg.append((ax(v), ay(d)))
        last = d
    o.append(f'<path d="{path(seg)}" stroke="{RED}" stroke-width="2.2"/></g>')
    for v in range(0, 41, 10):
        o.append(f'<text x="{ax(v):.1f}" y="{Y0 + 17}" text-anchor="middle">{v}</text>')
    for a in (0, 45, 90, 135, 180):
        o.append(f'<text x="{XA - 8}" y="{ay(-a * pi / 180) + 4:.1f}" text-anchor="end">{"−" if a else ""}{a}°</text>')
    o.append(f'<text x="{(XA + XB) / 2}" y="{Y0 + 39}" text-anchor="middle">energy E (MeV)</text>')
    o.append(f'<text transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">phase shift δ₀</text>')
    o.append(f'<path d="M72 16h28" stroke="{RED}" stroke-width="2.2"/><text x="106" y="20">shell</text>'
             f'<path d="M168 16h28" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/><text x="202" y="20">hard sphere, −kR</text>')
    # right panel
    fine = [EA + 0.05 * i for i in range(14)] + [7.1 + 0.02 * i for i in range(35)] + [7.8 + 0.05 * i for i in range(13)]
    o.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {Y1}V{Y0}H{X1}'
             + "".join(f"M{bx(v):.1f} {Y0}v4" for v in (6.5, 7, 7.5, 8))
             + "".join(f"M{X0} {by(s / 10):.1f}h-4" for s in range(5)) + '"/>'
             f'<path d="{path((bx(v), by(4 * pi * C / v / 100)) for v in (6.4, 6.8, 7.2, 7.6, 8, 8.4))}" stroke="{GREEN}" stroke-width="1.6" stroke-dasharray="2 3"/>')
    o.append(f'<path d="{path((bx(v), by(sigma(v))) for v in fine)}" stroke="{RED}" stroke-width="2.2"/>')
    o.append(f'<path d="{path((bx(v), by(breit_wigner(v))) for v in fine)}" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/></g>')
    for v in (6.5, 7, 7.5, 8):
        o.append(f'<text x="{bx(v):.1f}" y="{Y0 + 17}" text-anchor="middle">{v:.1f}</text>')
    for s in range(5):
        o.append(f'<text x="{X0 - 8}" y="{by(s / 10) + 4:.1f}" text-anchor="end">{s / 10:.1f}</text>')
    o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 39}" text-anchor="middle">energy E (MeV)</text>')
    o.append(f'<text transform="translate(372 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">cross section σ₀ (b)</text>')
    o.append(f'<path d="M416 16h28" stroke="{RED}" stroke-width="2.2"/><text x="450" y="20">exact</text>'
             f'<path d="M492 16h28" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/><text x="526" y="20">Breit-Wigner + backgr.</text>')
    o.append(f'<text x="{bx(8.4):.1f}" y="{by(0.355):.1f}" fill="{GREEN}" text-anchor="end">limit 4π/k²</text>')
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
