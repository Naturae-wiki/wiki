"""Atomic form factors of three ions and calculated powder patterns of NaCl and KCl.

Left: form factors f(q) of Na+, Cl- and K+ (Waasmaier-Kirfel fits, coefficients below).
Right: relative intensities m |F|^2 (1 + cos^2 2theta) / (sin^2 theta cos theta) for Cu K-alpha1
radiation, thermal motion and absorption neglected; m is the number of equivalent reflections.
Used by content/condensed-matter-physics/crystal-structure/structure-factor.md.

Run: python figures/condensed-matter-physics/crystal-structure/form-factors-and-powder-patterns.py
"""
from itertools import product
from math import asin, cos, degrees, exp, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 320, 262, 34
LAM = 0.15406  # nm
# ion: constant c, amplitudes a_i, exponents b_i (0.01 nm^2), for f = c + sum a_i exp(-b_i s^2),
# with s = q / 4 pi in units of 10 / nm
FIT = {
    "Na+": (0.0453, (3.14869, 4.073989, 0.767888, 0.995612, 0.968249),
            (2.594987, 6.046925, 0.070139, 14.122657, 0.217037)),
    "Cl-": (-34.916603, (1.061802, 7.139886, 6.524271, 2.355626, 35.829403),
            (0.144727, 1.171795, 19.467655, 60.320301, 0.000436)),
    "K+": (0.257164, (-17.609339, 1.494873, 7.150305, 10.899569, 15.808228),
            (18.840979, 0.053453, 0.81294, 22.264105, 14.351593)),
}


def f(ion, q):
    """Form factor at q in 1/nm."""
    c, a, b = FIT[ion]
    s2 = (q / 40 / pi) ** 2
    return c + sum(x * exp(-y * s2) for x, y in zip(a, b))


def pattern(cation, a):
    """List of (indices, 2 theta in degrees, relative intensity) for a rock-salt chloride."""
    mult = {}
    for hkl in product(range(-4, 5), repeat=3):
        key = tuple(sorted(map(abs, hkl), reverse=True))
        mult[key] = mult.get(key, 0) + 1
    peaks = []
    for hkl, m in mult.items():
        n = sum(x * x for x in hkl)
        if not 0 < n <= 20 or len({x % 2 for x in hkl}) > 1:
            continue
        q, th = 2 * pi * sqrt(n) / a, asin(LAM * sqrt(n) / 2 / a)
        big_f = 4 * (f(cation, q) + (-1) ** hkl[0] * f("Cl-", q))
        peaks.append((hkl, degrees(2 * th),
                      m * big_f ** 2 * (1 + cos(2 * th) ** 2) / (sin(th) ** 2 * cos(th))))
    top = max(p[2] for p in peaks)
    return sorted((p[0], p[1], 100 * p[2] / top) for p in peaks)


def px(q):
    return 48 + q / 60 * 250


def py(v):
    return Y0 - v / 20 * (Y0 - Y1)


def tx(t):
    return 372 + (t - 20) / 60 * 312


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


SUP = {"Na+": "Na⁺", "Cl-": "Cl⁻", "K+": "K⁺"}
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">', '<g fill="none">']
for ion, color, dash in (("Na+", RED, "7 4"), ("Cl-", GREEN, ""), ("K+", BLUE, "2 4")):
    pts = " ".join(f"{px(q):.1f},{py(f(ion, q)):.1f}" for q in range(0, 61, 2))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2.2"'
               + (f' stroke-dasharray="{dash}"/>' if dash else "/>"))
ticks = "".join(f"M{px(q)} {Y0}v4" for q in range(0, 61, 10))
ticks += "".join(f"M{px(0)} {py(v):.1f}h-4" for v in range(0, 21, 5))
BASE = (138, Y0)  # base lines of the two patterns
SCALE = 82
ticks += "".join(f"M{tx(t):.1f} {b}v4" for b in BASE for t in range(20, 81, 10))
out.append(f'<path d="M{px(0)} {Y1}V{Y0}H{px(60)}M{tx(20)} {BASE[0]}H{tx(80)}M{tx(20)} {BASE[1]}H{tx(80)}{ticks}" '
           f'stroke="{INK}"/>')
out.append("</g>")
for q in range(0, 61, 10):
    out.append(text(px(q), Y0 + 17, q))
for v in range(0, 21, 5):
    out.append(text(px(0) - 7, py(v) + 4, v, anchor="end"))
out.append(text(px(30), Y0 + 38, 'q (nm⁻¹)'))
out.append(text(0, 0, 'form factor f',
                extra=f' transform="translate(15 {(Y0 + Y1) / 2:.0f}) rotate(-90)"'))
out.append(text(px(5), py(8.2), SUP["Na+"], RED))
out.append(text(px(12.5), py(18.2), SUP["K+"] + " dotted", BLUE, "start"))
out.append(text(px(7.4), py(12.6), SUP["Cl-"], GREEN))
for (name, cation, a), base in zip((("NaCl", "Na+", 0.564), ("KCl", "K+", 0.629)), BASE):
    out.append(text(tx(80), base - 88, name, anchor="end", extra=' font-weight="bold"'))
    for hkl, t, i in pattern(cation, a):
        odd = hkl[0] % 2
        x, top = tx(t), base - i / 100 * SCALE
        color = RED if odd else INK
        out.append(f'<path d="M{x:.1f} {base}V{min(top, base - 1):.1f}" stroke="{color}" stroke-width="{3 if odd else 2}"/>')
        out.append(text(x, top - 5, "".join(map(str, hkl)), color, extra=' font-size="10"'))
for t in range(20, 81, 10):
    for b in BASE:
        out.append(text(tx(t), b + 17, t))
out.append(text(tx(50), Y0 + 38, 'scattering angle 2θ (degrees)'))
out.append(text(0, 0, "relative intensity", extra=f' transform="translate(354 {(Y0 + Y1) / 2:.0f}) rotate(-90)"'))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
if __name__ == "__main__":
    print(pattern("Na+", 0.564), pattern("K+", 0.629), sep="\n")
