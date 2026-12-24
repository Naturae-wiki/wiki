"""Universality of the order-parameter exponent: the Ising model on three two-dimensional lattices.

Left: exact spontaneous magnetization of the honeycomb, square and triangular lattices (coordination
number 3, 4, 6) against k_B T / J. The critical temperatures differ. Right: the same three functions
against the distance |t| = 1 - T/T_c on logarithmic axes, with the mean-field result (z = 4) for
comparison. The three lattices share the slope 1/8; mean-field theory has slope 1/2.
Used by content/statistical-mechanics/critical-phenomena/universality.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/critical-phenomena/universality-three-lattices.py
"""
from math import exp, log, log10, sinh, sqrt, tanh
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
Y0, Y1 = 252, 24
L, R, PW = 56, 402, 262
T_LO, T_HI, M_LO = 1e-4, 0.3, 0.015
# distances below T_c at which the left curves are drawn, denser where m falls steeply
BELOW = (.9, .8, .7, .6, .5, .4, .35, .3, .25, .2, .15, .1, .06, .03, .015, .006, .002, 5e-4, 1e-4, 1e-5, 1e-7)


def honeycomb(T):
    z = exp(-2 / T)
    return 1 - 16 * z**3 * (1 + z**3) / ((1 - z) ** 3 * (1 - z * z) ** 3)


def square(T):
    return 1 - sinh(2 / T) ** -4


def triangular(T):
    u = exp(-4 / T)
    return 1 - 16 * u**3 / ((1 + 3 * u) * (1 - u) ** 3)


# name, m^8 as a function of k_B T / J, critical temperature, colour, dashes
LATTICES = [("honeycomb", honeycomb, 2 / log(2 + sqrt(3)), GREEN, "2 3"),
            ("square", square, 2 / log(1 + sqrt(2)), RED, "7 4"),
            ("triangular", triangular, 4 / log(3), BLUE, "")]


def mean_field(t):
    """Positive solution of m = tanh(m / (1 - t))."""
    lo, hi = 1e-9, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if tanh(mid / (1 - t)) > mid else (lo, mid)
    return lo


def xl(T): return L + T / 4 * PW
def yl(m): return Y0 - m / 1.08 * (Y0 - Y1)
def xr(t): return R + log10(t / T_LO) / log10(T_HI / T_LO) * PW
def yr(m): return Y0 - log10(m / M_LO) / log10(1.3 / M_LO) * (Y0 - Y1)


def line(pts, color, dash="", width=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
decades = (1e-4, 1e-3, 1e-2, 1e-1)
path = f"M{L} {Y1}V{Y0}h{PW}M{R} {Y1}V{Y0}h{PW}"
path += "".join(f"M{xl(T):.1f} {Y0}v5" for T in range(5)) + "".join(f"M{xr(t):.1f} {Y0}v5" for t in decades)
path += "".join(f"M{L} {yl(m):.1f}h-5" for m in (0, .5, 1)) + "".join(f"M{R} {yr(m):.1f}h-5" for m in (.02, .05, .1, .2, .5, 1))
out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')

ts = [T_LO * (T_HI / T_LO) ** (i / 30) for i in range(31)]
for name, f, tc, color, dash in LATTICES:
    pts = [(xl(.05), yl(1))] + [(xl(tc * (1 - t)), yl(f(tc * (1 - t)) ** .125)) for t in BELOW]
    out.append(line(pts + [(xl(tc), yl(0))], color, dash))
    out.append(line([(xr(t), yr(f(tc * (1 - t)) ** .125)) for t in ts], color, dash))
    print(f"{name}: k_B T_c / J = {tc:.4f}, amplitude B = {(f(tc * (1 - 1e-6)) / 1e-6) ** .125:.4f}")
out.append(line([(xr(t), yr(mean_field(t))) for t in ts], INK, "9 3 2 3", 1.5))

for T, m, name, color in ((.38, .5, "honeycomb", GREEN), (1.58, .34, "square", RED), (2.62, .5, "triangular", BLUE)):
    out.append(f'<text x="{xl(T):.1f}" y="{yl(m):.1f}" fill="{color}">{name}</text>')
out.append(f'<text x="{xr(1.4e-4):.1f}" y="{yr(.26):.1f}">three lattices, slope 1/8</text>')
out.append(f'<text x="{xr(4e-3):.1f}" y="{yr(.05):.1f}">mean field, slope 1/2</text>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{xl(T):.1f}" y="{Y0 + 18}">{T}</text>' for T in range(5)]
out += [f'<text x="{xr(t):.1f}" y="{Y0 + 18}">{s}</text>' for t, s in zip(decades, ("0.0001", "0.001", "0.01", "0.1"))]
out.append(f'<text x="{L + 70}" y="{Y0 + 42}" text-anchor="start">temperature k<tspan dy="3" font-size="9">B</tspan><tspan dy="-3">T / J</tspan></text>')
out.append(f'<text x="{R}" y="{Y0 + 42}" text-anchor="start">distance below the transition, |t| = 1 − T/T<tspan dy="3" font-size="9">c</tspan></text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)">magnetization per spin m</text>')
out.append(f'<text transform="translate(358 {(Y0 + Y1) / 2}) rotate(-90)">magnetization per spin m</text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="{L - 8}" y="{yl(m) + 4:.1f}">{m:g}</text>' for m in (0, .5, 1)]
out += [f'<text x="{R - 8}" y="{yr(m) + 4:.1f}">{m:g}</text>' for m in (.02, .05, .1, .2, .5, 1)]
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
