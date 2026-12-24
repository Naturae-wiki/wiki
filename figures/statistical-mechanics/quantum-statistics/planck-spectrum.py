"""Planck's law: scaled frequency spectrum with its two limits, and wavelength spectra.

Left: energy density per unit frequency in units of 8 pi (kT)^3/(hc)^3 times h, that is
x^3/(e^x - 1) with x = h nu/kT, with the Rayleigh-Jeans (x^2) and Wien (x^3 e^-x) forms.
Right: spectral radiance per unit wavelength at 4000, 5000 and 6000 K, with the peaks given by
Wien's displacement law and the visible band 400-700 nm.
Used by content/statistical-mechanics/quantum-statistics/blackbody-radiation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/quantum-statistics/planck-spectrum.py
"""
from math import exp, expm1, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
PLANCK, C, KB = 6.62607015e-34, 299792458.0, 1.380649e-23  # exact SI values
WIEN_B = 2.897771955e-3      # Wien displacement constant, m K
W, H = 680, 310
Y0, Y1 = 256, 26             # pixel rows of the bottom and the top of both plots
XA, XB, XC, XD = 56, 316, 402, 664  # columns of both plots
X_MAX, S_MAX = 10.0, 2.0     # left plot: x = h nu/kT and scaled energy density
L_MAX, B_MAX = 2000.0, 35.0  # right plot: wavelength in nm, radiance in kW/(m^2 sr nm)


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", fill=INK, bg=0):
    """Label at (x, y); bg is the width of a white box drawn behind it."""
    box = ""
    if bg:
        left = {"start": x, "middle": x - bg / 2, "end": x - bg}[anchor]
        box = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{bg + 4}" height="15" fill="#fff"/>'
    return f'{box}<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}">{s}</text>'


def path(points, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def left(x, s):
    """Left plot: x and scaled energy density -> pixels."""
    return XA + x / X_MAX * (XB - XA), Y0 - s / S_MAX * (Y0 - Y1)


def right(nm, b):
    """Right plot: wavelength in nm and radiance -> pixels."""
    return XC + nm / L_MAX * (XD - XC), Y0 - b / B_MAX * (Y0 - Y1)


def radiance(nm, t):
    """Planck radiance per unit wavelength in kW/(m^2 sr nm)."""
    lam = nm * 1e-9
    return 2 * PLANCK * C ** 2 / lam ** 5 / expm1(PLANCK * C / (lam * KB * t)) * 1e-12


def planck(x):
    """x^3/(e^x - 1), with its limit 0 at x = 0."""
    return x ** 3 / expm1(x) if x else 0.0


# --- Left: scaled spectrum ---
out.append(f'<path d="M{XA} {Y1}V{Y0}H{XB}" fill="none" stroke="{INK}"/>')
ticks = "".join(f"M{left(x, 0)[0]:.1f} {Y0}v4" for x in range(0, 11, 2))
ticks += "".join(f"M{XA} {left(0, s / 2)[1]:.1f}h-4" for s in range(5))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
for x in range(0, 11, 2):
    out.append(text(left(x, 0)[0], Y0 + 17, x, "middle"))
for s in range(5):
    out.append(text(XA - 8, left(0, s / 2)[1] + 4, f"{s / 2:g}", "end"))
out.append(path([left(i * sqrt(2) / 20, (i * sqrt(2) / 20) ** 2) for i in range(21)], BLUE, "7 4"))
out.append(path([left(i / 5, (i / 5) ** 3 * exp(-i / 5)) for i in range(51)], GREEN, "2 4"))
out.append(path([left(i / 5, planck(i / 5)) for i in range(51)], RED))
peak = left(2.8214, planck(2.8214))
out.append(f'<circle cx="{peak[0]:.1f}" cy="{peak[1]:.1f}" r="4" fill="{RED}"/>')
out.append(text(peak[0] + 4, peak[1] - 9, f"peak at {it('x')} = 2.82"))
rows = (("Rayleigh–Jeans", BLUE, "7 4"), ("Planck", RED, ""), ("Wien", GREEN, "2 4"))
for i, (label, color, dash) in enumerate(rows):
    y = 100 + 18 * i
    out.append(path([(200, y), (226, y)], color, dash))
    out.append(text(232, y + 4, label))
out.append(text((XA + XB) / 2, Y0 + 40, "x = hν / kT", "middle"))
out.append(f'<text transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'scaled energy density</text>')

# --- Right: wavelength spectra ---
v0, v1 = right(400, 0)[0], right(700, 0)[0]
out.append(f'<rect x="{v0:.1f}" y="{Y1}" width="{v1 - v0:.1f}" height="{Y0 - Y1}" fill="{INK}" '
           f'fill-opacity="0.08"/>')
out.append(text((v0 + v1) / 2, 18, "visible", "middle"))
out.append(f'<path d="M{XC} {Y1}V{Y0}H{XD}" fill="none" stroke="{INK}"/>')
ticks = "".join(f"M{right(n, 0)[0]:.1f} {Y0}v4" for n in range(0, 2001, 500))
ticks += "".join(f"M{XC} {right(0, b)[1]:.1f}h-4" for b in range(0, 31, 10))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
for n in range(0, 2001, 500):
    out.append(text(right(n, 0)[0], Y0 + 17, n, "middle"))
for b in range(0, 31, 10):
    out.append(text(XC - 8, right(0, b)[1] + 4, b, "end"))
for i, (t, color, dash) in enumerate(((6000, RED, ""), (5000, BLUE, "7 4"), (4000, GREEN, "2 4"))):
    out.append(path([right(n, radiance(n, t)) for n in range(100, 2001, 20)], color, dash))
    top = WIEN_B / t * 1e9
    p = right(top, radiance(top, t))
    out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4" fill="{color}"/>')
    y = 60 + 18 * i
    out.append(path([(530, y), (556, y)], color, dash))
    out.append(text(562, y + 4, f"{t} K, {top:.0f} nm"))
out.append(text(530, 44, "temperature, peak"))
out.append(text((XC + XD) / 2, Y0 + 40, "wavelength (nm)", "middle"))
out.append(f'<text transform="translate(360 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'radiance (kW m⁻² sr⁻¹ nm⁻¹)</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
