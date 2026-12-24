"""Beta spectra of copper-64 and the Kurie plot of its electron branch.

Left: allowed spectra dN/dT = F(Z', T) p E (Q - T)^2 for the electrons (Q = 0.580 MeV, daughter
zinc, Z' = 30) and positrons (Q = 0.653 MeV, daughter nickel, Z' = 28 with the sign reversed),
each scaled to unit area, and the electron spectrum with F = 1.
Right: sqrt[(dN/dT) / (F p E)] for the electrons is a straight line that ends at Q; dividing by
p E alone, without the Fermi function, leaves a curve.
F is the relativistic Fermi function of a point charge, cut off at the nuclear radius.
Used by content/nuclear-physics/decays/beta-decay.md.

Writes a small hand-built SVG (no matplotlib). Needs scipy for the complex gamma function.
Run: python figures/nuclear-physics/decays/beta-spectrum-and-kurie-plot.py
"""
from math import exp, pi, sqrt
from pathlib import Path

from scipy.special import loggamma

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
ALPHA, ME, HBARC = 1 / 137.035999, 0.51099895, 197.32698
QE, QP = 0.5796, 0.6526


def fermi(z, t, a=64):
    """Fermi function; z > 0 for electrons, z < 0 for positrons."""
    if z == 0:
        return 1.0
    w = 1 + t / ME
    p = sqrt(w * w - 1)
    g, y = sqrt(1 - (ALPHA * z) ** 2), ALPHA * z * w / p
    r = 1.2 * a ** (1 / 3) * ME / HBARC
    return (2 * (1 + g) * (2 * p * r) ** (2 * g - 2) * exp(pi * y)
            * exp(2 * loggamma(g + 1j * y).real - 2 * loggamma(2 * g + 1).real))


def spectrum(z, q, n=60):
    """Points (T, dN/dT) with unit area, by the trapezoidal rule."""
    ts = [q * (1e-4 + (1 - 1e-4) * i / n) for i in range(n + 1)]
    ys = [fermi(z, t) * sqrt(t * t + 2 * t * ME) * (t + ME) * (q - t) ** 2 for t in ts]
    area = sum((ts[i + 1] - ts[i]) * (ys[i] + ys[i + 1]) / 2 for i in range(n))
    return [(t, y / area) for t, y in zip(ts, ys)]


W, H, Y0, Y1 = 700, 320, 265, 30
sx = lambda t: 50 + t / 0.7 * 275
sy = lambda y: Y0 - y / 3.6 * (Y0 - Y1)
kx = lambda t: 410 + t / 0.7 * 275
ky = lambda y: Y0 - y / 1.9 * (Y0 - Y1)
line = lambda pts, fx, fy, st: ('<polyline points="' + " ".join(f"{fx(a):.1f},{fy(b):.1f}" for a, b in pts)
                                + f'" fill="none" stroke-width="2" {st}/>')
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<path d="M50 {Y1}V{Y0}H325M410 {Y1}V{Y0}H685'
     + "".join(f"M{f(k / 10):.1f} {Y0}v4" for f in (sx, kx) for k in range(0, 8, 2))
     + "".join(f"M50 {sy(k):.1f}h-4" for k in range(4))
     + "".join(f"M410 {ky(k / 2):.1f}h-4" for k in range(4)) + f'" fill="none" stroke="{INK}"/>']
el = spectrum(30, QE)
o.append(line(spectrum(0, QE), sx, sy, f'stroke="{INK}" stroke-dasharray="2 4"'))
o.append(line(el, sx, sy, f'stroke="{BLUE}"'))
o.append(line(spectrum(-28, QP), sx, sy, f'stroke="{RED}" stroke-dasharray="8 4"'))
ref = 0.2 * QE  # both Kurie curves are scaled to agree here
scale = (QE - ref)
o.append(line([(0, QE / scale), (QE, 0)], kx, ky, f'stroke="{BLUE}"'))
o.append(line([(t, sqrt(fermi(30, t) / fermi(30, ref)) * (QE - t) / scale)
               for t in [0.017 + (QE - 0.017) * i / 50 for i in range(51)]],
              kx, ky, f'stroke="{INK}" stroke-dasharray="7 4"'))
o.append('<g text-anchor="middle">')
o += [f'<text x="{f(k / 10):.1f}" y="{Y0 + 18}">{k / 10:.1f}</text>' for f in (sx, kx) for k in range(0, 8, 2)]
for x in (187, 547):
    o.append(f'<text x="{x}" y="{Y0 + 40}">kinetic energy T (MeV)</text>')
o.append('<text x="187" y="16">energy spectra of ⁶⁴Cu</text><text x="547" y="16">Kurie plot of the electrons</text>'
         '<text transform="translate(18 148) rotate(-90)">probability per MeV</text>'
         '<text transform="translate(368 148) rotate(-90)">Kurie function (scaled)</text></g><g text-anchor="end">')
o += [f'<text x="43" y="{sy(k) + 4:.1f}">{k}</text>' for k in range(4)]
o += [f'<text x="403" y="{ky(k / 2) + 4:.1f}">{k / 2:.1f}</text>' for k in range(4)]
o.append("</g>")
for y, st, s in ((42, f'stroke="{BLUE}"', "electrons, daughter ⁶⁴Zn"),
                 (60, f'stroke="{RED}" stroke-dasharray="8 4"', "positrons, daughter ⁶⁴Ni"),
                 (78, f'stroke="{INK}" stroke-dasharray="2 4"', "electrons, no Coulomb")):
    o.append(f'<path d="M150 {y - 4}h26" stroke-width="2" {st}/><text x="182" y="{y}">{s}</text>')
for y, st, s in ((42, f'stroke="{BLUE}"', "divided by F p E"),
                 (60, f'stroke="{INK}" stroke-dasharray="7 4"', "divided by p E only")):
    o.append(f'<path d="M530 {y - 4}h26" stroke-width="2" {st}/><text x="562" y="{y}">{s}</text>')
o.append(f'<path d="M{kx(QE):.1f} {ky(.36):.1f}V{ky(.04):.1f}m-3 -6l3 6l3 -6" fill="none" stroke="{BLUE}"/>'
         f'<text x="{kx(QE):.1f}" y="{ky(.42):.1f}" text-anchor="middle" fill="{BLUE}">'
         f'Q = 0.580 MeV</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
