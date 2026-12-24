"""Why fusion rates depend so steeply on temperature.

Left: for two protons at 15 million K, the Boltzmann factor exp(-E/kT), the tunnelling factor
exp(-b/sqrt(E)) and their product, the Gamow peak; each curve is scaled to its own maximum in the plot.
Right: power per unit mass and density from the pp chain and from the CNO cycle, for a gas with 70 per
cent of hydrogen and 1.4 per cent of nitrogen-14 by mass (all the C, N and O of the cycle), from
numerical integrals of the reaction rates with S(0) = 4.01e-22 keV b (p + p) and 1.66 keV b (p + N-14),
26.2 and 25.0 MeV per helium nucleus, no electron screening.
Used by content/astrophysics/stars/stellar-nucleosynthesis.md.

Writes a small hand-built SVG (no matplotlib) next to this script. Needs scipy.
Run: python figures/astrophysics/stars/gamow-peak-and-hydrogen-burning.py
"""
from math import exp, log10, pi, sqrt
from pathlib import Path

from scipy.constants import atomic_mass, c, e, fine_structure, k
from scipy.integrate import quad
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
KEV = 1e3 * e
W, H, Y0, Y1 = 700, 350, 285, 34


def rate(z, a, s_factor, t):
    """<sigma v> in m^3/s for a proton on a nucleus of charge z and mass a; s_factor in keV b."""
    m = 1.0073 * a / (1.0073 + a) * atomic_mass
    b = pi * fine_structure * z * sqrt(2 * m * c**2)
    e0 = (b * k * t / 2) ** (2 / 3)
    integral = quad(lambda x: exp(-x / (k * t) - b / sqrt(x)), e0 / 30, 12 * e0, points=[e0], limit=200)[0]
    return sqrt(8 / (pi * m)) * (k * t) ** -1.5 * s_factor * KEV * 1e-28 * integral


def pp(t, x=0.70):
    n = x / (1.00783 * atomic_mass)
    return n * n / 2 * rate(1, 1.0073, 4.01e-22, t) * 13.1 * 1e3 * KEV


def cno(t, x=0.70, z=0.014):
    return x / (1.00783 * atomic_mass) * z / (14.003 * atomic_mass) * rate(7, 14.003, 1.66, t) * 25.0 * 1e3 * KEV


def lx(en):
    return 40 + en / 20 * 270


def ly(v):
    return Y0 - 0.88 * v * (Y0 - Y1)


def rx(t):
    return 410 + log10(t / 6e6) / log10(4e7 / 6e6) * 270


def ry(p):
    return Y0 - (log10(p) + 10) / 8 * (Y0 - Y1)


def line(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
            f'stroke="{color}" stroke-width="2.3"{d}/>')


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


T = 1.5e7
KT = k * T / KEV
B = pi * fine_structure * sqrt(1.0073 * atomic_mass * c**2 / KEV)     # sqrt(keV); 2 m = 1.0073 u
E0 = (B * KT / 2) ** (2 / 3)
es = [0.1 + 0.25 * i for i in range(80)] + [20]
peak = exp(-E0 / KT - B / sqrt(E0))
prod = [exp(-x / KT - B / sqrt(x)) / peak for x in es]
cross = brentq(lambda t: pp(t) - cno(t), 1e7, 3e7)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<path d="M40 {Y1}V{Y0}H310M410 {Y1}V{Y0}H680' + "".join(f"M{lx(v):.0f} {Y0}v5" for v in range(0, 21, 5))
       + "".join(f"M{rx(v * 1e6):.1f} {Y0}v5" for v in (6, 10, 15, 20, 30, 40))
       + "".join(f"M410 {ry(10.0**v):.1f}h-5" for v in range(-10, -1, 2)) + f'" fill="none" stroke="{INK}"/>',
       '<polygon points="' + " ".join(f"{lx(x):.1f},{ly(v):.1f}" for x, v in zip(es, prod))
       + f' {lx(20):.1f},{Y0} {lx(0.1):.1f},{Y0}" fill="{RED}" fill-opacity="0.18"/>',
       line([(lx(x), ly(exp(-x / KT))) for x in es], BLUE, "8 4"),
       line([(lx(x), ly(exp(B / sqrt(20) - B / sqrt(x)))) for x in es], GREEN, "2 3"),
       line([(lx(x), ly(v)) for x, v in zip(es, prod)], RED),
       f'<path d="M{lx(E0):.1f} {ly(1):.1f}V{Y0}M{rx(cross):.1f} {ry(pp(cross)):.1f}V{Y0}" stroke="{INK}" '
       f'stroke-dasharray="3 3"/>']
ts = [6e6 * 1.05**i for i in range(39)] + [4e7]
out.append(line([(rx(t), ry(pp(t))) for t in ts], RED))
out.append(line([(rx(t), ry(cno(t))) for t in ts if 1e-10 < cno(t) < 1e-2], BLUE, "8 4"))
out += [text(lx(v), Y0 + 20, str(v), INK, "middle") for v in range(0, 21, 5)]
out += [text(rx(v * 1e6), Y0 + 20, str(v), INK, "middle") for v in (6, 10, 15, 20, 30, 40)]
sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
out += [text(401, ry(10.0**v) + 5, "10" + str(v).translate(sup), INK, "end") for v in range(-10, -1, 2)]
out += [text(175, 20, "two protons at 15 million K", INK, "middle"), text(545, 20, "hydrogen burning", INK, "middle"),
        text(175, Y0 + 44, "energy of the collision (keV)", INK, "middle"),
        text(545, Y0 + 44, "temperature (million K)", INK, "middle"),
        '<text transform="translate(26 160) rotate(-90)" text-anchor="middle">each scaled to its maximum</text>',
        '<text transform="translate(354 160) rotate(-90)" text-anchor="middle">power / density (W m³ kg⁻²)</text>',
        text(lx(0.55), ly(1.07), "thermal", BLUE), text(lx(14.6), ly(0.62), "tunnelling", GREEN, "end"),
        text(lx(E0) + 10, ly(1.02), "product", RED), text(rx(6.6e6), ry(pp(7e6)) - 34, "pp chain", RED),
        text(rx(2.45e7), ry(cno(2.6e7)) - 6, "CNO cycle", BLUE, "end"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"Gamow peak at {E0:.2f} keV, kT = {KT:.2f} keV; crossover at {cross:.3g} K")
