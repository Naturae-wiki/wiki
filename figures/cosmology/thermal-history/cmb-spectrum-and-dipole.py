"""Cosmic microwave background: spectrum at last scattering and today, and the dipole.

(a) Planck spectra at 2974 K (redshift 1090) and at 2.7255 K, on logarithmic axes. Redshift slides
the curve along a line of slope 3 without changing its shape. (b) Temperature against the angle
from the direction of the Sun's motion, for a speed of 370 km/s; the shaded band shows the size of
the remaining fluctuations, 0.1 mK, to scale.
Used by content/cosmology/thermal-history/cosmic-microwave-background.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/thermal-history/cmb-spectrum-and-dipole.py
"""
from math import cos, expm1, log10, radians
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 340
Y0, Y1 = 278, 44
HP, KB, C = 6.62607015e-34, 1.380649e-23, 2.99792458e8
T0, Z, V = 2.7255, 1090, 3.6982e5
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def planck(nu, T):
    """Spectral radiance in MJy/sr (1 MJy = 1e-20 W/m^2/Hz)."""
    return 2 * HP * nu**3 / C**2 / expm1(HP * nu / (KB * T)) / 1e-20


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def line(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2.4"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       text(8, 20, "(a) The same spectrum, redshifted", "start"),
       text(376, 20, "(b) Temperature around the sky", "start")]

# --- (a) ---
L, R, XA, XB, VA, VB = 62, 330, 9, 15.2, -1, 13
def px(nu): return L + (log10(nu) - XA) / (XB - XA) * (R - L)
def py(b): return Y0 - (log10(b) - VA) / (VB - VA) * (Y0 - Y1)


out.append(f'<rect x="{px(4e14):.1f}" y="{Y1}" width="{px(7.5e14) - px(4e14):.1f}" height="{Y0 - Y1}" fill="{GREEN}" fill-opacity="0.25"/>')
out.append(text(px(3.3e14), py(10**5.2), "visible", "end", GREEN))
out.append(f'<path d="M{L} {Y1}V{Y0}H{R}" fill="none" stroke="{INK}"/>')
for n in range(9, 16):
    out.append(f'<path d="M{px(10.0**n):.1f} {Y0}v4" stroke="{INK}"/>' + (text(px(10.0**n), Y0 + 20, "10" + str(n).translate(SUP)) if n % 2 else ""))
for n in (0, 4, 8, 12):
    out.append(f'<path d="M{L} {py(10.0**n):.1f}h-4" stroke="{INK}"/>' + text(L - 7, py(10.0**n) + 4, "1" if n == 0 else "10" + str(n).translate(SUP), "end"))
for T, color, dash in ((T0 * (1 + Z), RED, "7 4"), (T0, BLUE, "")):
    nus = [10 ** (9 + i / 16) for i in range(100)]
    out.append(line([(px(n), py(planck(n, T))) for n in nus if HP * n < 60 * KB * T and planck(n, T) > 0.1], color, dash))
p0 = 2.82144 * KB * T0 / HP
p1 = p0 * (1 + Z)
print(f"peaks: {p0:.4g} Hz {planck(p0, T0):.4g} MJy/sr;  {p1:.4g} Hz {planck(p1, T0 * (1 + Z)):.4g} MJy/sr")
a, b = (px(p1), py(planck(p1, T0 * (1 + Z)))), (px(p0), py(planck(p0, T0)))
u = [a[i] + 0.06 * (b[i] - a[i]) for i in (0, 1)]
v = [a[i] + 0.93 * (b[i] - a[i]) for i in (0, 1)]
out.append(f'<path d="M{u[0]:.1f} {u[1]:.1f}L{v[0]:.1f} {v[1]:.1f}m-1 -9l1 9l8 -4" fill="none" stroke="{INK}"/>')
out.append(text(px(2.2e9), py(10**9.3), "2974 K", "start", RED))
out.append(text(px(2.2e9), py(10**8.2), "z = 1090", "start", RED))
out.append(text(px(1.3e12), py(10**2), "2.7255 K", "start", BLUE))
out.append(text(px(1.3e12), py(10**0.9), "today", "start", BLUE))
out.append(text((L + R) / 2, Y0 + 44, "frequency / Hz"))
out.append(text(0, 0, "radiance / MJy per sr", extra=f' transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)"'))

# --- (b) ---
L, R, VM = 440, 658, 5.0
def px(t): return L + t / 180 * (R - L)
def py(d): return (Y0 + Y1) / 2 - d / VM * (Y0 - Y1) / 2


dip = lambda t: T0 * V / C * cos(radians(t)) * 1e3
out.append(f'<path d="M{L} {Y1}V{Y0}H{R}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{L} {py(0):.1f}H{R}" stroke="{INK}" stroke-dasharray="1 4"/>')
for t in (0, 45, 90, 135, 180):
    out.append(f'<path d="M{px(t):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(t), Y0 + 20, f"{t}°"))
for temp in (2722, 2724, 2726, 2728, 2730):
    d = temp - T0 * 1e3
    out.append(f'<path d="M{L} {py(d):.1f}h-4" stroke="{INK}"/>' + text(L - 7, py(d) + 4, temp, "end"))
ts = range(0, 181, 9)
out.append('<polygon points="' + " ".join(f"{px(t):.1f},{py(dip(t) + 0.1):.1f}" for t in ts) + " "
           + " ".join(f"{px(t):.1f},{py(dip(t) - 0.1):.1f}" for t in reversed(ts)) + f'" fill="{BLUE}"/>')
out.append(text(px(62), py(2.9), "towards our motion:", "start"))
out.append(text(px(62), py(2.9) + 16, "3.4 mK warmer", "start"))
out.append(text((L + R) / 2, Y0 + 44, "angle from the direction of motion"))
out.append(text(0, 0, "temperature / mK", extra=f' transform="translate({L - 50} {(Y0 + Y1) // 2}) rotate(-90)"'))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
