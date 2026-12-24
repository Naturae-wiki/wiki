"""Scaling collapse of the magnetization of the square-lattice Ising model in a field.

Left: magnetization per spin m against the field h (in units of the coupling J) at six temperatures
near T_c, from a Monte Carlo simulation run by this script (Swendsen-Wang cluster updates, fixed seed,
start from all spins up, periodic 128 x 128 lattice). Right: the same points as m/|t|^(1/8) against
h/(J |t|^(15/8)), where t = (T - T_c)/T_c. They fall on two curves, one for each sign of t. The dashed
lines are exact limits: the spontaneous magnetization below T_c and the linear response above it. The
slope of the second uses an amplitude taken from the literature (C_LIT below), not from the simulation.
Used by content/statistical-mechanics/critical-phenomena/scaling-hypothesis.md.

Writes a small hand-built SVG (no matplotlib) next to this script; takes about half a minute.
Run: python figures/statistical-mechanics/critical-phenomena/scaling-data-collapse.py
"""
from math import log, log10, sqrt
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320
Y0, Y1 = 262, 24
KC = log(1 + sqrt(2)) / 2       # J / (k_B T_c)
SIDE, SWEEPS = 128, 500
FIELDS = (.003, .006, .012, .03, .06, .12)
SERIES = [(-.1, BLUE, "square"), (-.05, BLUE, "circle"), (-.025, BLUE, "triangle"),
          (.025, RED, "triangle"), (.05, RED, "circle"), (.1, RED, "square")]
B_EXACT = (8 * sqrt(2) * KC) ** .125        # m = B |t|^(1/8) just below T_c, from the exact formula
C_LIT = .9625817                            # literature value: amplitude of k_B T chi just above T_c
C_EXACT = C_LIT * KC                        # m = C (h/J) t^(-7/4) just above T_c


SITES = SIDE * SIDE
grid = np.arange(SITES).reshape(SIDE, SIDE)
ENDS = np.stack([np.tile(grid.ravel(), 2),      # the two ends of every bond
                 np.concatenate([np.roll(grid, -1, 0).ravel(), np.roll(grid, -1, 1).ravel()])])


def magnetization(t, h, rng):
    """Mean m at T = (1 + t) T_c and field h (units of J), with its statistical error.

    Parallel neighbours are joined with probability 1 - exp(-2K). Given the clusters, one of n sites
    points up with probability 1 / (1 + exp(-2nKh)), so its mean contribution to m is n tanh(nKh) / SITES.
    """
    K = KC / (1 + t)
    up = np.ones(SITES, bool)
    m = []
    for n in range(SWEEPS + SWEEPS // 10):
        a, b = ENDS[:, (up[ENDS[0]] == up[ENDS[1]]) & (rng.random(2 * SITES) < 1 - np.exp(-2 * K))]
        bonds = coo_matrix((np.ones(a.size, np.int8), (a, b)), shape=(SITES, SITES))
        count, lab = connected_components(bonds, directed=False)
        size = np.bincount(lab)
        mean = np.tanh(size * K * h)
        up = (rng.random(count) < (1 + mean) / 2)[lab]
        if n >= SWEEPS // 10:       # the first tenth lets the lattice reach equilibrium
            m.append((size * mean).sum() / SITES)
    blocks = np.reshape(m, (20, -1)).mean(1)
    return float(blocks.mean()), float(blocks.std(ddof=1) / sqrt(20))


def axis(v, lo, hi, a, b):
    """Logarithmic scale from [lo, hi] to pixels [a, b]."""
    return a + log10(v / lo) / log10(hi / lo) * (b - a)


L, R, PW = 56, 402, 262
XL, YL = (.002, .2), (.06, 1.2)
XR, YR = (.1, 300), (.05, 2.2)


def xl(v): return axis(v, *XL, L, L + PW)
def yl(v): return axis(v, *YL, Y0, Y1)
def xr(v): return axis(v, *XR, R, R + PW)
def yr(v): return axis(v, *YR, Y0, Y1)


def mark(kind, x, y, color):
    fill = color if color == BLUE else "#fff"      # filled below T_c, open above
    style = f'fill="{fill}" stroke="{color}" stroke-width="1.4"'
    if kind == "square":
        return f'<rect x="{x - 3.5:.1f}" y="{y - 3.5:.1f}" width="7" height="7" {style}/>'
    if kind == "circle":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.8" {style}/>'
    return f'<path d="M{x:.1f} {y - 5:.1f}l4.6 8h-9.2z" {style}/>'


def line(pts, color, dash="", width=1.2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
path = f"M{L} {Y1}V{Y0}h{PW}M{R} {Y1}V{Y0}h{PW}"
path += "".join(f"M{xl(v):.1f} {Y0}v5" for v in (.002, .01, .1)) + "".join(f"M{xr(v):.1f} {Y0}v5" for v in (.1, 1, 10, 100))
path += "".join(f"M{L} {yl(v):.1f}h-5" for v in (.1, .2, .5, 1)) + "".join(f"M{R} {yr(v):.1f}h-5" for v in (.1, .2, .5, 1, 2))
out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')
out.append(line([(xr(.1), yr(B_EXACT)), (xr(12), yr(B_EXACT))], BLUE, "6 3"))
out.append(line([(xr(YR[0] / C_EXACT), Y0), (xr(3), yr(3 * C_EXACT))], RED, "6 3"))

rng = np.random.default_rng(1)
points = []
for t, color, kind in SERIES:
    row = []
    for h in FIELDS:
        m, err = magnetization(t, h, rng)
        x, y = h / abs(t) ** 1.875, m / abs(t) ** .125
        print(f"t = {t:+.3f}  h/J = {h:.3f}  m = {m:.4f} +- {err:.4f}   x = {x:8.3f}  y = {y:.4f}", flush=True)
        row.append((h, m, x, y))
    out.append(line([(xl(h), yl(m)) for h, m, *_ in row], color, "" if t < 0 else "2 3", 1))
    points += [mark(kind, xl(h), yl(m), color) + mark(kind, xr(x), yr(y), color) for h, m, x, y in row]
out += points

for i, (t, color, kind) in enumerate(SERIES):
    x, y = L + 150, 166 + 15 * i
    out.append(mark(kind, x, y - 4, color))
    out.append(f'<text x="{x + 10}" y="{y}">t = {"−" if t < 0 else "+"}{abs(t):g}</text>')
out.append(f'<text x="{xr(.12):.1f}" y="{yr(1.42):.1f}" fill="{BLUE}">below T<tspan dy="3" font-size="9">c</tspan></text>')
out.append(f'<text x="{xr(1.6):.1f}" y="{yr(.33):.1f}" fill="{RED}">above T<tspan dy="3" font-size="9">c</tspan></text>')
out.append('<g text-anchor="middle">')
for v in (.002, .01, .1):
    out.append(f'<text x="{xl(v):.1f}" y="{Y0 + 18}">{v:g}</text>')
for v in (.1, 1, 10, 100):
    out.append(f'<text x="{xr(v):.1f}" y="{Y0 + 18}">{v:g}</text>')
out.append(f'<text x="{L + PW / 2}" y="{Y0 + 42}">field h / J</text>')
out.append(f'<text x="{R + 60}" y="{Y0 + 42}" text-anchor="start">scaled field h / (J |t|<tspan dy="-4" font-size="9">15/8</tspan><tspan dy="4">)</tspan></text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)">magnetization per spin m</text>')
out.append(f'<text transform="translate(362 {(Y0 + Y1) / 2 + 92}) rotate(-90)" text-anchor="start">scaled magnetization m / |t|<tspan dy="-4" font-size="9">1/8</tspan></text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="{L - 8}" y="{yl(v) + 4:.1f}">{v:g}</text>' for v in (.1, .2, .5, 1)]
out += [f'<text x="{R - 8}" y="{yr(v) + 4:.1f}">{v:g}</text>' for v in (.1, .2, .5, 1, 2)]
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
