"""Order-parameter exponent beta of the Ising model from the magnetization below T_c.

Left: magnetization against t = 1 - T/T_c on logarithmic axes for mean-field theory, the exact
square lattice and the simple cubic lattice. Right: local slope of the same data, which tends to
beta as t -> 0.
The cubic-lattice points are simulated here with the Metropolis algorithm (fixed seed, start from all
spins up) on periodic lattices of 16^3 to 48^3 spins, using the published critical coupling
J/(k_B T_c) = 0.221654626. The script prints each magnetization with its statistical error.
Used by content/statistical-mechanics/critical-phenomena/critical-exponents.md.

Writes a small hand-built SVG (no matplotlib) next to this script; takes about half a minute.
Run: python figures/statistical-mechanics/critical-phenomena/order-parameter-exponent.py
"""
from math import log, log10, sinh, sqrt, tanh
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 300
Y0, Y1 = 250, 24
TC2 = 2 / log(1 + sqrt(2))
K3 = 0.221654626            # J / (k_B T_c) of the simple cubic lattice
RUNS = [(.01, 48, 10000), (.02, 40, 7000), (.05, 32, 6000), (.1, 24, 5000), (.2, 16, 5000)]  # t, side, sweeps
T_LO, T_HI = 1e-3, 0.3


def square(t):
    return (1 - sinh(2 / (TC2 * (1 - t))) ** -4) ** 0.125


def mean_field(t):
    lo, hi = 1e-9, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if tanh(mid / (1 - t)) > mid else (lo, mid)
    return lo


def cubic(t, side, sweeps, rng):
    """Mean |magnetization| of side^3 spins at T = (1 - t) T_c, and its statistical error.

    Checkerboard updates: the two sublattices are stored apart, as arrays of side x side x side/2,
    because all spins of one sublattice can be updated together.
    """
    i, j = np.indices((side, side))
    odd = ((i + j) % 2 == 1)[:, :, None]
    spins = [np.ones((side, side, side // 2), np.int8) for _ in range(2)]
    accept = np.exp(-2 * K3 / (1 - t) * np.arange(-6, 7)).astype(np.float32)  # index: s * (sum of neighbours) + 6
    m = []
    for n in range(sweeps + sweeps // 10):
        for c in (0, 1):
            s, o = spins[c], spins[1 - c]
            around = (np.roll(o, 1, 0) + np.roll(o, -1, 0) + np.roll(o, 1, 1) + np.roll(o, -1, 1) + o
                      + np.where(odd ^ (c == 1), np.roll(o, -1, 2), np.roll(o, 1, 2)))
            s[rng.random(s.shape, dtype=np.float32) < accept[s * around + 6]] *= -1
        if n >= sweeps // 10:       # the first tenth lets the lattice reach equilibrium
            m.append(abs(spins[0].mean() + spins[1].mean()) / 2)
    blocks = np.reshape(m, (20, -1)).mean(1)
    return float(blocks.mean()), float(blocks.std(ddof=1) / sqrt(20))


def slope(f, t):
    return log(f(t * 1.01) / f(t / 1.01)) / log(1.01 ** 2)


def x(t, x0):
    return x0 + log10(t / T_LO) / log10(T_HI / T_LO) * 260


def yl(m):
    return Y0 - log10(m / 0.04) / log10(1.1 / 0.04) * (Y0 - Y1)


def yr(b):
    return Y0 - b / 0.55 * (Y0 - Y1)


def poly(pts, color, dash="", width=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def square_mark(a, b):
    return f'<rect x="{a - 4:.1f}" y="{b - 4:.1f}" width="8" height="8" fill="{GREEN}"/>'


rng = np.random.default_rng(1)
CUBIC = []
for t, side, sweeps in RUNS:
    m, err = cubic(t, side, sweeps, rng)
    CUBIC.append((t, m))
    print(f"cubic lattice, t = {t}: m = {m:.4f} +- {err:.4f}")

L, R = 56, 402
ts = [T_LO * (T_HI / T_LO) ** (i / 40) for i in range(41)]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
path = f"M{L} {Y1}V{Y0}h260M{R} {Y1}V{Y0}h260"
for x0 in (L, R):
    path += "".join(f"M{x(t, x0):.1f} {Y0}v5" for t in (.001, .01, .1))
    path += "".join(f"M{x(k * d, x0):.1f} {Y0}v3" for d in (.001, .01, .1) for k in range(2, 10) if k * d <= T_HI)
path += "".join(f"M{L} {yl(m):.1f}h-5" for m in (.05, .1, .2, .5, 1))
path += "".join(f"M{R} {yr(b):.1f}h-5" for b in (0, .1, .2, .3, .4, .5))
out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')

out.append(poly([(x(t, L), yl(square(t))) for t in ts], RED, "7 4"))
out.append(poly([(x(t, L), yl(mean_field(t))) for t in ts], BLUE))
t0, m0 = CUBIC[0]
guide = [(t, m0 * (t / t0) ** 0.3264) for t in (T_LO, 0.1)]
out.append(poly([(x(t, L), yl(m)) for t, m in guide], GREEN, "2 4", 1.4))
out += [square_mark(x(t, L), yl(m)) for t, m in CUBIC]

for b, color in ((.5, BLUE), (.3264, GREEN), (.125, RED)):
    out.append(f'<path d="M{R} {yr(b):.1f}h260" stroke="{color}" stroke-width=".8" stroke-dasharray="1 3"/>')
out.append(poly([(x(t, R), yr(slope(square, t))) for t in ts], RED, "7 4"))
out.append(poly([(x(t, R), yr(slope(mean_field, t))) for t in ts], BLUE))
for (ta, ma), (tb, mb) in zip(CUBIC, CUBIC[1:]):
    out.append(square_mark(x(sqrt(ta * tb), R), yr(log(mb / ma) / log(tb / ta))))

for px, py, s, color in (
        (x(.0013, L), yl(.84), "square lattice (exact)", RED),
        (x(.0013, L), yl(.41), "cubic lattice", GREEN),
        (x(.0013, L), yl(.335), "(simulation)", GREEN),
        (x(.006, L), yl(.085), "mean field", BLUE),
        (x(.0013, R), yr(.455), "mean field, 1/2", BLUE),
        (x(.0013, R), yr(.342), "cubic lattice, 0.326", GREEN),
        (x(.0013, R), yr(.145), "square lattice, 1/8", RED)):
    out.append(f'<text x="{px:.1f}" y="{py:.1f}" fill="{color}">{s}</text>')

out.append('<g text-anchor="middle">')
for x0 in (L, R):
    for t in (.001, .01, .1):
        out.append(f'<text x="{x(t, x0):.1f}" y="{Y0 + 18}">{t:g}</text>')
    out.append(f'<text x="{x0 + 18}" y="{Y0 + 39}" text-anchor="start">distance below the transition, 1 − T/T'
               f'<tspan dy="3" font-size="9">c</tspan></text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)">magnetization per spin m</text>')
out.append(f'<text transform="translate(362 {(Y0 + Y1) / 2 + 100}) rotate(-90)" text-anchor="start">local slope d ln m / d ln(1 − T/T<tspan dy="3" font-size="9">c</tspan><tspan dy="-3">)</tspan></text></g>')
out.append('<g text-anchor="end">')
for m in (.05, .1, .2, .5, 1):
    out.append(f'<text x="{L - 8}" y="{yl(m) + 4:.1f}">{m:g}</text>')
for b in (0, .1, .2, .3, .4, .5):
    out.append(f'<text x="{R - 8}" y="{yr(b) + 4:.1f}">{b:g}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
