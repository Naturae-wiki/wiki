"""Comoving Hubble radius and curvature through inflation and the later eras.

Inflation: 65 e-folds at constant H, ending at a reheating temperature of 1e15 GeV (instantaneous
reheating, a proportional to 1/T). Afterwards H^2 = H0^2 (Or/a^4 + Om/a^3 + OL).
(a) log10 of c/(aH) in units of c/H0. (b) log10 |Omega - 1|, proportional to 1/(aH)^2, set to 1 at
the start of inflation.
Used by content/cosmology/inflation/inflationary-expansion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/inflation/comoving-hubble-radius.py
"""
from math import log, log10, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 340
Y0, Y1 = 272, 46
OR, OM = 9.1e-5, 0.31
OL = 1 - OR - OM
N = 65
T_R, T_0 = 1e15 * 1.160452e13, 2.725     # kelvin
XF = log10(T_0 / T_R)                    # log10 of a at the end of inflation
XI = XF - N / log(10)                    # and at its start


def radius(x):
    """log10 of the comoving Hubble radius over c/H0, at log10(a) = x."""
    if x < XF:
        return radius(XF) + (XF - x)     # constant H: proportional to 1/a
    a = 10 ** x
    return -log10(a * sqrt(OR / a ** 4 + OM / a ** 3 + OL))


def curvature(x):
    return 2 * (radius(x) - radius(XI))


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def power(n):
    """10 to the n with superscript digits."""
    return "1" if n == 0 else "10" + str(n).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


XMIN, XMAX = -58, 2
def px(x, left): return left + (x - XMIN) / (XMAX - XMIN) * 262


def plot(left, func, top, bottom, ticks, ylabel, title):
    def py(v): return Y0 - (v - bottom) / (top - bottom) * (Y0 - Y1)
    o = [text(left - 58, 20, title, "start"),
         f'<rect x="{px(XI, left):.1f}" y="{Y1}" width="{px(XF, left) - px(XI, left):.1f}" '
         f'height="{Y0 - Y1}" fill="{RED}" fill-opacity="0.10"/>',
         f'<path d="M{left} {Y1}V{Y0}H{left + 262}" fill="none" stroke="{INK}"/>',
         text((px(XI, left) + px(XF, left)) / 2, Y0 - 8, "inflation", color=RED)]
    for x in (-50, -40, -30, -20, -10, 0):
        o.append(f'<path d="M{px(x, left):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(x, left), Y0 + 20, power(x)))
    for v in ticks:
        o.append(f'<path d="M{left} {py(v):.1f}h-4" stroke="{INK}"/>' + text(left - 7, py(v) + 4, power(v), "end"))
    xs = [XI, XF] + [XF + i * (-5 - XF) / 4 for i in range(1, 5)] + [-5 + i / 10 for i in range(1, 56)]
    pts = " ".join(f"{px(x, left):.1f},{py(func(x)):.1f}" for x in xs)
    o.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
    o.append(text(left + 131, Y0 + 44, "scale factor (1 today)"))
    o.append(text(0, 0, ylabel, extra=f' transform="translate({left - 50} {(Y0 + Y1) // 2}) rotate(-90)"'))
    return o, py


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
o, py = plot(66, radius, 8, -30, (0, -10, -20), "comoving radius × H₀/c", "(a) Comoving Hubble radius")
out += o
out.append(f'<path d="M66 {py(0):.1f}H328" stroke="{INK}" stroke-width="1.4" stroke-dasharray="7 4"/>')
out.append(text(198, py(0) - 8, "visible universe", "start"))
out.append(text(262, py(-17), "c/(aH)", "start", BLUE))
o, py = plot(408, curvature, 6, -66, (0, -20, -40, -60), "|Ω − 1|", "(b) Departure from flatness")
out += o
out.append(f'<path d="M408 {py(-2):.1f}H670" stroke="{INK}" stroke-width="1.6" stroke-dasharray="2 4"/>')
out.append(text(545, py(-2) - 8, "limit today: 0.01", "start"))
print("start of inflation: log10 a =", round(XI, 2), " radius there:", round(radius(XI), 2))
print("minimum N:", round(-radius(XF) * log(10), 2), " |Omega-1| today:", round(curvature(0), 2))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
