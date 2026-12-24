"""Jeans instability: growth of small disturbances, and Jeans mass during collapse.

Left: omega^2 = cs^2 k^2 - 4 pi G rho0 in units of 4 pi G rho0, against k / k_J: negative values mean growth.
Right: Jeans mass against density of molecular gas, for gas kept at 10 K and for a simple model in which
the gas stops cooling near 2e10 molecules per cm^3 and then heats as rho^(2/3).
Used by content/astrophysics/interstellar-medium-and-star-formation/jeans-instability.md.

Writes a small hand-built SVG next to this script.
Run: python figures/astrophysics/interstellar-medium-and-star-formation/jeans-dispersion-and-mass.py
"""
from math import log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
G, KB, MH, MSUN = 6.674e-11, 1.381e-23, 1.6735e-27, 1.989e30
W, H, TOP, BOT = 660, 330, 34, 270
N_OPAQUE = 2e10     # molecules per cm^3 above which the radiation is trapped (order of magnitude)


def jeans_mass(n, t):
    """Jeans mass in solar masses, for n molecules H2 per cm^3 at temperature t."""
    rho, cs = 2.8 * MH * n * 1e6, sqrt(KB * t / (2.33 * MH))
    return pi**2.5 / 6 * cs**3 / (G**1.5 * sqrt(rho)) / MSUN


def temp(n):
    return 10 * (1 + (n / N_OPAQUE) ** (2 / 3))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def line(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
               f'stroke="{color}" stroke-width="2.2"{d}/>')


def path(d, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{INK}"{extra}/>')


# --- Left: dispersion relation ---
def lx(k):
    return 56 + k / 2 * 240


def ly(w2):
    return BOT - (w2 + 1.5) / 4.5 * (BOT - TOP)


out.append(f'<rect x="{lx(0):.0f}" y="{ly(0):.1f}" width="{lx(1) - lx(0):.0f}" height="{BOT - ly(0):.1f}" fill="{RED}" opacity="0.13"/>')
path(f"M{lx(0)} {TOP}V{BOT}H{lx(2)}M{lx(0)} {ly(0):.1f}H{lx(2)}")
for w in range(-1, 4):
    path(f"M{lx(0)} {ly(w):.1f}h-5")
    text(lx(0) - 8, ly(w) + 5, str(w).replace("-", "−"), "end")
for k in (0, 0.5, 1, 1.5, 2):
    path(f"M{lx(k)} {BOT}v5")
    text(lx(k), BOT + 20, f"{k:g}")
ks = [i / 40 for i in range(81)]
line([(lx(k), ly(k * k)) for k in ks if k * k <= 3], BLUE, "6 4")
line([(lx(k), ly(k * k - 1)) for k in ks], RED)
text(lx(1.02), ly(2.35), "sound alone", "end", BLUE)
text(lx(1.42), ly(0.3), "with gravity", "start", RED)
text(lx(0.5), ly(-1.28), "collapse", color=RED)
text(lx(1.5), ly(-0.6), "sound waves")
text((lx(0) + lx(2)) / 2, BOT + 42, 'wavenumber / Jeans wavenumber')
text(0, 0, "ω² / (4πGρ₀)", extra=f' transform="translate(18 {(TOP + BOT) / 2:.0f}) rotate(-90)"')


# --- Right: Jeans mass against density ---
def rx(ln):
    return 398 + (ln - 2) / 12 * 246


def ry(lm):
    return BOT - (lm + 4) / 6 * (BOT - TOP)


def power(n):
    return "10" + str(n).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


path(f"M{rx(2):.0f} {TOP}V{BOT}H{rx(14):.0f}")
for n in range(2, 15, 2):
    path(f"M{rx(n):.0f} {BOT}v5")
    if n % 4 == 2:
        text(rx(n), BOT + 20, power(n))
for m in range(-4, 3):
    path(f"M{rx(2):.0f} {ry(m):.1f}h-5")
    if m % 2 == 0:
        text(rx(2) - 8, ry(m) + 5, "1" if m == 0 else power(m), "end")
grid = [2 + i / 5 for i in range(61)]
line([(rx(n), ry(log10(jeans_mass(10**n, 10)))) for n in grid if jeans_mass(10**n, 10) > 1e-4], BLUE, "6 4")
line([(rx(n), ry(log10(jeans_mass(10**n, temp(10**n))))) for n in grid], RED)
best = min((jeans_mass(10 ** (i / 100), temp(10 ** (i / 100))), i / 100) for i in range(200, 1400))
print(f"smallest Jeans mass {best[0]:.2g} Msun at n = {10**best[1]:.2g} per cm3")
out.append(f'<circle cx="{rx(best[1]):.1f}" cy="{ry(log10(best[0])):.1f}" r="4.5" fill="{RED}"/>')
text(rx(13.3), ry(-0.9), "heat trapped", "end", RED)
text(rx(11.5), ry(-3.6), "10 K", "end", BLUE)
text(rx(4.9), ry(1.0), "cools freely", "start")
text((rx(2) + rx(14)) / 2, BOT + 42, "H₂ molecules per cm³")
text(0, 0, "Jeans mass (solar masses)", extra=f' transform="translate(352 {(TOP + BOT) / 2:.0f}) rotate(-90)"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
