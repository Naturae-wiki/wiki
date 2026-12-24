"""Optical theorem for a hard sphere of radius R.
Left: the forward amplitude f(0) for kR = 3, built by adding the terms (2l+1) f_l in the complex
plane; its height is k sigma / 4 pi. Right: total cross section against kR from 4 pi Im f(0) / k
(line) and from the numerical integral of |f|^2 over all angles (dots).
Used by content/quantum-mechanics/scattering/optical-theorem.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/scattering/optical-theorem-hard-sphere.py
"""
from math import pi
from pathlib import Path

import numpy as np
from scipy.special import eval_legendre, spherical_jn, spherical_yn

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 320


def terms(x):
    """(2l+1) f_l / R for l = 0, 1, ... at kR = x."""
    n = np.arange(int(x + 8 + 4 * x ** (1 / 3)))
    j, y = spherical_jn(n, x), spherical_yn(n, x)
    return (2 * n + 1) * 1j / x * j / (j + 1j * y)


def sigma_forward(x):
    """sigma / (pi R^2) from the optical theorem."""
    return 4 * terms(x).sum().imag / x


def sigma_integral(x):
    """sigma / (pi R^2) from Gauss-Legendre integration of |f|^2."""
    t = terms(x)
    c, w = np.polynomial.legendre.leggauss(80)
    f = sum(a * eval_legendre(n, c) for n, a in enumerate(t))
    return 2 * float(np.sum(w * abs(f) ** 2))


X0, YB, SC = 220, 268, 95.0                 # left panel: origin and pixels per R
XA, XB, Y0, Y1 = 372, 660, 262, 40


def pt(z):
    return X0 + SC * z.real, YB - SC * z.imag


def rx(x):
    return XA + x / 12 * (XB - XA)


def ry(s):
    return Y0 - s / 4.4 * (Y0 - Y1)


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    t = terms(3.0)
    tot = pt(t.sum())
    o.append(f'<g fill="none" stroke="{INK}"><path d="M40 {YB}H300M{X0} {YB + 6}V34"/>'
             f'<path d="' + "".join(f"M{X0 + SC * v:.1f} {YB}v4" for v in (-1.5, -1, -0.5, 0.5))
             + "".join(f"M{X0} {YB - SC * v:.1f}h4" for v in (0.5, 1, 1.5, 2)) + '"/>'
             f'<path d="M{tot[0]:.1f} {tot[1]:.1f}H{X0}" stroke-dasharray="2 3"/>'
             f'<path d="M{X0} {YB}L{tot[0]:.1f} {tot[1]:.1f}" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/>')
    z, dots, labels = 0j, [], []
    for n in range(5):
        a, z = z, z + t[n]
        (xa, ya), (xb, yb) = pt(a), pt(z)
        o.append(f'<path d="M{xa:.1f} {ya:.1f}L{xb:.1f} {yb:.1f}" stroke="{RED}" stroke-width="2.4"/>')
        dots.append(f'<circle cx="{xb:.1f}" cy="{yb:.1f}" r="3" fill="{RED}"/>')
        if n in (1, 2, 3):
            dx, dy, anc = {1: (12, 14, "start"), 2: (-8, 8, "end"), 3: (-8, 10, "end")}[n]
            labels.append(f'<text x="{(xa + xb) / 2 + dx:.1f}" y="{(ya + yb) / 2 + dy:.1f}" '
                          f'text-anchor="{anc}" fill="{RED}">ℓ = {n}</text>')
    o += ["</g>"] + dots + labels
    for v in (-1.5, -1, -0.5, 0.5):
        o.append(f'<text x="{X0 + SC * v:.1f}" y="{YB + 17}" text-anchor="middle">{str(v).replace("-", "−")}</text>')
    for v in (0.5, 1, 1.5, 2):
        side = f'x="{X0 - 6}" text-anchor="end"' if v <= 1 else f'x="{X0 + 9}"'
        o.append(f'<text {side} y="{YB - SC * v + 4:.1f}">{v}</text>')
    o.append(f'<text x="{X0 + 8}" y="{tot[1] - 4:.1f}">kσ/4πR = {t.sum().imag:.2f}</text>')
    o.append(f'<text x="{tot[0]:.1f}" y="{tot[1] - 10:.1f}" text-anchor="middle" fill="{BLUE}">f(0)/R</text>')
    o.append(f'<text x="170" y="{YB + 39}" text-anchor="middle">Re f(0)/R</text>'
             f'<text x="{X0 + 8}" y="38">Im f(0)/R</text><text x="30" y="20">hard sphere, kR = 3</text>')
    # right panel
    o.append(f'<g fill="none" stroke="{INK}"><path d="M{XA} {Y1}V{Y0}H{XB}'
             + "".join(f"M{rx(v):.1f} {Y0}v4" for v in range(0, 13, 2))
             + "".join(f"M{XA} {ry(v):.1f}h-4" for v in range(5)) + '"/>'
             f'<path d="M{XA} {ry(2):.1f}H{XB}" stroke="{GREEN}" stroke-width="1.6" stroke-dasharray="2 3"/>')
    xs = np.concatenate([[0.02], np.arange(0.2, 12.01, 0.2)])
    o.append(f'<path d="M' + "L".join(f"{rx(v):.1f} {ry(sigma_forward(v)):.1f}" for v in xs)
             + f'" stroke="{RED}" stroke-width="2.2"/></g>')
    for v in range(1, 13):
        o.append(f'<circle cx="{rx(v):.1f}" cy="{ry(sigma_integral(float(v))):.1f}" r="4" fill="{BLUE}"/>')
    for v in range(0, 13, 2):
        o.append(f'<text x="{rx(v):.1f}" y="{Y0 + 17}" text-anchor="middle">{v}</text>')
    for v in range(5):
        o.append(f'<text x="{XA - 8}" y="{ry(v) + 4:.1f}" text-anchor="end">{v}</text>')
    o.append(f'<path d="M440 56h28" stroke="{RED}" stroke-width="2.2"/><text x="476" y="60">4π Im f(0)/k</text>'
             f'<circle cx="454" cy="78" r="4" fill="{BLUE}"/><text x="476" y="82">|f|² integrated over angles</text>')
    o.append(f'<text x="{rx(0) + 6:.1f}" y="{ry(2) + 16:.1f}" fill="{GREEN}">limit 2</text>')
    o.append(f'<text x="{(XA + XB) / 2}" y="{Y0 + 39}" text-anchor="middle">kR</text>')
    o.append(f'<text transform="translate(342 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">σ / πR²</text>')
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
