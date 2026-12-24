"""Ionization inside a Stroemgren sphere, and the later expansion of an HII region.

A star emitting Q = 1e49 ionizing photons per second in pure hydrogen of 100 atoms per cm^3.
Left: neutral fraction of the hydrogen against distance, from a numerical solution of ionization balance,
(1 - x) sigma S/(4 pi r^2) = x^2 n alpha_B, together with dS/dr = -4 pi r^2 n^2 x^2 alpha_B. All photons are
given 18.6 eV, the mean for a 40 000 K blackbody, with cross-section 6.3e-22 (13.6/18.6)^3 m^2.
Right: radius against time during the pressure-driven expansion, R = R_S (1 + 7 c t / 4 R_S)^(4/7).
Used by content/astrophysics/interstellar-medium-and-star-formation/hii-regions.md.

Writes a small hand-built SVG (no matplotlib) next to this script. Needs scipy.
Run: python figures/astrophysics/interstellar-medium-and-star-formation/stromgren-sphere-and-expansion.py
"""
from math import log10, pi, sqrt
from pathlib import Path

from scipy.constants import k, m_p
from scipy.integrate import solve_ivp

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
PC, YR = 3.0857e16, 3.156e7
Q, N, ALPHA, SIGMA = 1e49, 1e8, 2.59e-19, 6.3e-22 * (13.6 / 18.6) ** 3
RS = (3 * Q / (4 * pi * N * N * ALPHA)) ** (1 / 3)
SOUND = sqrt(2 * k * 1e4 / m_p)
W, H, Y0, Y1 = 700, 340, 278, 34


def neutral(r, s):
    """Neutral fraction 1 - x where s photons per second still survive at radius r."""
    a = max(s, 0) * SIGMA / (4 * pi * r * r * N * ALPHA)      # (1 - x) a = x^2
    x = 2 / (1 + sqrt(1 + 4 / a)) if a > 1e-12 else 0.0
    return 1 - x if a < 1e3 else x * x / a


def slope(r, y):
    x = 1 - neutral(r, y[0] * Q)
    return [-4 * pi * r * r * N * N * ALPHA * x * x / Q]


sol = solve_ivp(slope, (1e-3 * RS, 1.2 * RS), [1.0], method="LSODA", rtol=1e-9, atol=1e-14, dense_output=True,
                max_step=1e-3 * RS)


def frac(u):
    return neutral(u * RS, float(sol.sol(u * RS)[0]) * Q)


def lx(u):
    return 66 + u * RS / PC / 3.6 * 250


def ly(f):
    """1 near the top, 1e-6 at the bottom."""
    return Y1 + 12 - log10(f) / 6 * (Y0 - Y1 - 12)


def rx(t):
    return 420 + t / 3 * 256


def ry(r):
    return Y0 - r / 20 * (Y0 - Y1)


def radius(t):
    """Radius in pc after t million years of expansion."""
    return RS / PC * (1 + 7 * SOUND * t * 1e6 * YR / (4 * RS)) ** (4 / 7)


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


us = [0.035 + 0.03 * i for i in range(32)] + [0.985 + 0.001 * i for i in range(30)] + [1.05, 1.14]
pts = " ".join(f"{lx(u):.1f},{ly(frac(u)):.1f}" for u in us)
grow = " ".join(f"{rx(t / 20):.1f},{ry(radius(t / 20)):.1f}" for t in range(61))
sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<rect x="{lx(0):.1f}" y="{Y1}" width="{lx(1) - lx(0):.1f}" height="{Y0 - Y1}" fill="{RED}" fill-opacity="0.13"/>',
       f'<path d="M66 {Y1}V{Y0}H316M420 {Y1}V{Y0}H676'
       + "".join(f"M{66 + v / 3.6 * 250:.1f} {Y0}v5M{rx(v):.1f} {Y0}v5" for v in range(4))
       + "".join(f"M66 {ly(10.0**-v):.1f}h-5" for v in range(0, 7, 2))
       + "".join(f"M420 {ry(v):.1f}h-5" for v in range(0, 21, 5)) + f'" fill="none" stroke="{INK}"/>',
       f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.3"/>',
       f'<path d="M420 {ry(RS / PC):.1f}H676" stroke="{INK}" stroke-dasharray="4 4"/>',
       f'<polyline points="{grow}" fill="none" stroke="{RED}" stroke-width="2.3"/>',
       f'<circle cx="66" cy="{Y0}" r="6" fill="{INK}"/>']
for v in range(4):
    out += [text(66 + v / 3.6 * 250, Y0 + 21, str(v), INK, "middle"), text(rx(v), Y0 + 21, str(v), INK, "middle")]
out += [text(57, ly(10.0**-v) + 5, "1" if v == 0 else "10" + str(-v).translate(sup), INK, "end") for v in range(0, 7, 2)]
out += [text(411, ry(v) + 5, str(v), INK, "end") for v in range(0, 21, 5)]
out += [text(191, 20, "fraction of neutral hydrogen", INK, "middle"), text(548, 20, "expansion afterwards", INK, "middle"),
        text(191, Y0 + 45, "distance from the star (pc)", INK, "middle"),
        text(548, Y0 + 45, "time (million years)", INK, "middle"),
        '<text transform="translate(380 156) rotate(-90)" text-anchor="middle">radius (pc)</text>',
        text(lx(0.45), ly(0.05), "HII, ionized", RED, "middle"), text(lx(1.07), ly(0.2), "HI", BLUE, "middle"),
        text(674, ry(RS / PC) + 18, "Strömgren radius", INK, "end"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
if __name__ == "__main__":
    lo = next(u for u in us if frac(u) > 0.1)
    hi = next(u for u in us if frac(u) > 0.9)
    print(f"R_S = {RS / PC:.3f} pc, mean free path {1 / (N * SIGMA) / PC:.2e} pc, sigma {SIGMA:.3g}")
    print(f"neutral fraction at R_S/2: {frac(0.5):.2e}; from 10 to 90 per cent neutral between {lo} and {hi} R_S")
    print("R after 1 and 3 Myr:", radius(1), radius(3), "sound", SOUND)
