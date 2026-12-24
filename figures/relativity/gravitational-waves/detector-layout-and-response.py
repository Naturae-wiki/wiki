"""Interferometric gravitational-wave detector: layout and response.

Left: laser, recycling mirror, beam splitter and two arm cavities (not to scale). Right: amplitude
of the phase difference per unit strain, for a wave arriving perpendicular to 4 km arms, with a
single round trip and with overcoupled cavities of finesse 450.
Used by content/relativity/gravitational-waves/interferometric-detectors.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/gravitational-waves/detector-layout-and-response.py
"""
from cmath import exp
from math import log10, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 310
L, LAM, C, FINESSE = 4000.0, 1.064e-6, 2.99792458e8, 450.0


def reflectivity():
    """Solve finesse = pi sqrt(r) / (1 - r) for the inner mirror, with a perfect end mirror."""
    s = (-pi + (pi * pi + 4 * FINESSE**2) ** 0.5) / (2 * FINESSE)
    return s * s


def simple(f):
    x = 2 * pi * f * L / C
    return 4 * pi * L / LAM * abs(sin(x) / x)


def cavity(f):
    r, x = reflectivity(), 2 * pi * f * L / C
    return simple(f) * (1 + r) / (1 - r) * abs((1 - r) / (1 - r * exp(-2j * x)))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- Left: layout. Splitter at (SX, SY)
SX, SY = 126, 200
out.append(f'<path d="M50 {SY}H286M{SX} {SY}V40" stroke="{RED}" stroke-width="2.5" fill="none"/>')
out.append(f'<path d="M{SX} {SY}V252" stroke="{RED}" stroke-width="2" stroke-dasharray="4 3"/>')
out.append(f'<path d="M{SX + 34} {SY}H286M{SX} {SY - 34}V40" stroke="{RED}" stroke-width="7" '
           'stroke-opacity="0.35"/>')
out.append(f'<rect x="12" y="{SY - 12}" width="40" height="24" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{SX - 14} {SY + 14}L{SX + 14} {SY - 14}" stroke="{INK}" stroke-width="2.5"/>')
mirrors = f"M82 {SY - 14}v28M{SX + 34} {SY - 14}v28M286 {SY - 14}v28"
mirrors += f"M{SX - 14} {SY - 34}h28M{SX - 14} 40h28"
out.append(f'<path d="{mirrors}" stroke="{BLUE}" stroke-width="5"/>')
out.append(f'<path d="M{SX - 11} 252h22a11 11 0 0 1 -22 0z" fill="{INK}"/>')
out.append(f'<text x="32" y="{SY + 30}" text-anchor="middle">laser</text>')
out.append(f'<text x="82" y="{SY - 21}" text-anchor="middle">R</text>')
out.append(f'<text x="{SX + 14}" y="{SY + 22}">S</text>')
out.append(f'<text x="{SX}" y="283" text-anchor="middle">photodetector</text>')
out.append(f'<text x="222" y="{SY - 14}" text-anchor="middle">4 km cavity</text>')
out.append(f'<text x="{SX + 14}" y="100">4 km cavity</text>')
out.append(f'<text x="286" y="{SY + 30}" text-anchor="middle">x</text>')
out.append(f'<text x="{SX - 28}" y="45">y</text>')
# --- Right: response, logarithmic axes
XL, XR, YB, YT = 378, 640, 250, 40
F0, F1, P0, P1 = 1, 4, 10, 14                     # decades


def px(f):
    return XL + (log10(f) - F0) / (F1 - F0) * (XR - XL)


def py(p):
    return YB - (log10(p) - P0) / (P1 - P0) * (YB - YT)


out.append(f'<path d="M{XL} {YT}V{YB}H{XR}" fill="none" stroke="{INK}"/>')
ticks = "".join(f"M{px(10**k):.1f} {YB}v5" for k in range(F0, F1 + 1))
ticks += "".join(f"M{XL} {py(10**k):.1f}h-5" for k in range(P0, P1 + 1))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
fs = [10 ** (F0 + (F1 - F0) * i / 60) for i in range(61)]
for func, color, dash in ((simple, BLUE, ' stroke-dasharray="7 4"'), (cavity, RED, "")):
    pts = " ".join(f"{px(f):.1f},{py(func(f)):.1f}" for f in fs)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
fc = C / (4 * L * FINESSE)
out.append(f'<path d="M{px(fc):.1f} {py(cavity(fc)) + 8:.1f}V{YB}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(f'<text x="{px(fc) + 6:.1f}" y="{YB - 10}">42 Hz</text>')
out.append(f'<text x="{px(300):.1f}" y="{py(1.6e13):.1f}" fill="{RED}">with cavities</text>')
out.append(f'<text x="{px(130):.1f}" y="{py(6.3e10):.1f}" fill="{BLUE}">simple arms</text>')
out.append('<g text-anchor="middle">')
for k, name in zip(range(F0, F1 + 1), ("10", "100", "1000", "10 000")):
    out.append(f'<text x="{px(10**k) - (6 if k == F1 else 0):.1f}" y="{YB + 21}">{name}</text>')
out.append(f'<text x="{(XL + XR) / 2}" y="{YB + 44}">frequency of the wave (Hz)</text></g>')
out.append('<g text-anchor="end">')
for k, name in zip(range(P0, P1 + 1), ("10¹⁰", "10¹¹", "10¹²", "10¹³", "10¹⁴")):
    out.append(f'<text x="{XL - 9}" y="{py(10**k) + 5:.1f}">{name}</text>')
out.append(f'</g><text x="{XL - 44}" y="20">phase per unit strain (rad)</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
