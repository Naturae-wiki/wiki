"""Neutron-proton scattering at low energy.
Left: s-wave cross section from the effective-range expansion against laboratory energy, for an
unpolarized beam (3/4 triplet + 1/4 singlet) and for each spin state alone.
Right: zero-energy radial functions in square wells fitted to each spin state; the straight outer
line, continued, crosses the axis at the scattering length.
Used by content/nuclear-physics/nuclear-force/nucleon-nucleon-scattering.md.

Writes a small hand-built SVG next to this script.
Run: python figures/nuclear-physics/nuclear-force/np-cross-section-and-scattering-lengths.py
"""
from math import log10, pi, sin, sqrt, tan
from pathlib import Path

from scipy.constants import e, hbar, m_n, m_p
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 720, 330
C = hbar**2 * (m_n + m_p) / (2 * m_n * m_p) / e * 1e24   # hbar^2 / 2 mu in MeV fm^2
AT, RT, AS, RS = 5.419, 1.753, -23.74, 2.77              # fm


def sigma(t_lab, a, r):
    """s-wave cross section in barns."""
    k2 = t_lab * m_p / (m_n + m_p) / C
    return 4 * pi / (k2 + (-1 / a + r * k2 / 2) ** 2) / 100


Y0, Y1 = 272, 40
XA, XB = 54, 350            # left panel, log10 T from -4 to 1
XC, XD = 392, 708           # right panel, r from -25 to 10 fm


def px(t):
    return XA + (log10(t) + 4) / 5 * (XB - XA)


def py(s):
    return Y0 - (log10(s) + 0.5) / 2.5 * (Y0 - Y1)


def rx(r):
    return XC + (r + 25) / 35 * (XD - XC)


def uy(u):
    return 175 - u * 78


def path(pts):
    return "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts)


def well(a, radius, lo, hi):
    """Wave number inside a square well with scattering length a."""
    return brentq(lambda k: radius - tan(k * radius) / k - a, lo, hi)


ts = [10 ** (-4 + i / 10) for i in range(51)]
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
o.append(f'<g fill="none" stroke="{INK}"><path d="M{XA} {Y1}V{Y0}H{XB}'
         + "".join(f"M{px(10.0 ** n):.1f} {Y0}v4" for n in range(-4, 2))
         + "".join(f"M{XA} {py(s):.1f}h-4" for s in (1, 10, 100)) + '"/>')
for a, r, col, dash in ((AS, RS, RED, "7 4"), (AT, RT, BLUE, "2 4")):
    o.append(f'<path d="{path((px(t), py(sigma(t, a, r))) for t in ts)}" stroke="{col}" '
             f'stroke-width="2" stroke-dasharray="{dash}"/>')
o.append(f'<path d="{path((px(t), py(0.75 * sigma(t, AT, RT) + 0.25 * sigma(t, AS, RS))) for t in ts)}" '
         f'stroke-width="2.4"/></g>')
for n, s in zip(range(-4, 2), ("10⁻⁴", "10⁻³", "0.01", "0.1", "1", "10")):
    o.append(f'<text x="{px(10.0 ** n):.1f}" y="{Y0 + 18}" text-anchor="middle">{s}</text>')
for s in (1, 10, 100):
    o.append(f'<text x="{XA - 8}" y="{py(s) + 4:.1f}" text-anchor="end">{s}</text>')
o.append(f'<text x="{(XA + XB) / 2}" y="{Y0 + 42}" text-anchor="middle">laboratory energy T (MeV)</text>')
o.append(f'<text transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">cross section (b)</text>')
o.append(f'<text x="{px(1.4e-4):.1f}" y="{py(71) - 9:.1f}" fill="{RED}">singlet alone, 70.8 b</text>')
o.append(f'<text x="{px(1.4e-4):.1f}" y="{py(20.5) - 9:.1f}">unpolarized beam, 20.5 b</text>')
o.append(f'<text x="{px(1.4e-4):.1f}" y="{py(3.7) - 9:.1f}" fill="{BLUE}">triplet alone, 3.7 b</text>')
o.append(f'<text x="{XA}" y="20" font-weight="bold">Neutron-proton cross section</text>')

# --- right: zero-energy waves, scaled to outer line u = (1 - r/a) ---
o.append(f'<text x="{XC}" y="20" font-weight="bold">Wave at zero energy, scaled</text>')
o.append(f'<g fill="none" stroke="{INK}"><path d="M{XC} {uy(0)}H{XD}M{rx(0):.1f} {Y1}V{Y0}'
         + "".join(f"M{rx(r):.1f} {uy(0) - 3}v6" for r in (-20, -10, 10)) + '"/>')
for a, radius, lo, hi, col, dash in ((AS, 2.65, 0.3, pi / 2 / 2.65 - 1e-9, RED, "7 4"),
                                     (AT, 2.1, pi / 2 / 2.1 + 1e-9, 1.4, BLUE, "2 4")):
    k = well(a, radius, lo, hi)
    amp = (1 - radius / a) / sin(k * radius)
    inside = [(rx(i * radius / 14), uy(amp * sin(k * i * radius / 14))) for i in range(15)]
    end = 9.6
    inside.append((rx(end), uy(1 - end / a)))
    o.append(f'<path d="{path(inside)}" stroke="{col}" stroke-width="2.4"/>')
    o.append(f'<path d="M{rx(min(a, 0)):.1f} {uy(1 - min(a, 0) / a):.1f}L{rx(radius):.1f} {uy(1 - radius / a):.1f}" '
             f'stroke="{col}" stroke-width="1.6" stroke-dasharray="{dash}"/>')
o.append("</g>")
o.append(f'<circle cx="{rx(AT):.1f}" cy="{uy(0)}" r="4.5" fill="{BLUE}"/>'
         f'<rect x="{rx(AS) - 4.5:.1f}" y="{uy(0) - 4.5}" width="9" height="9" fill="{RED}"/>')
for r in (-20, -10, 10):
    o.append(f'<text x="{rx(r):.1f}" y="{uy(0) + 18}" text-anchor="middle">{str(r).replace("-", "−")}</text>')
o.append(f'<text x="{rx(AS) - 4:.1f}" y="{uy(0) - 64}" fill="{RED}">singlet:</text>'
         f'<text x="{rx(AS) - 4:.1f}" y="{uy(0) - 48}" fill="{RED}">a = −23.7 fm</text>')
o.append(f'<text x="{rx(-14):.1f}" y="{uy(0) + 62}" fill="{BLUE}">triplet: a = +5.4 fm</text>')
o.append(f'<path d="M{rx(-14) + 134:.1f} {uy(0) + 56}L{rx(AT) - 5:.1f} {uy(0) + 6}" stroke="{BLUE}" fill="none"/>')
o.append(f'<text x="{(XC + XD) / 2}" y="{Y0 + 42}" text-anchor="middle">distance r (fm); broken lines: continuation</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
