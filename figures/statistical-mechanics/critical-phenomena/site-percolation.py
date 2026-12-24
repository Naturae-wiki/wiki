"""Site percolation on the square lattice, simulated by this script.

Top: one 40 x 40 lattice of random numbers, a site being occupied when its number is below p, for
three values of p; the largest cluster is drawn dark, all others light.
Bottom left: probability that a cluster joins the top row to the bottom row of an L x L lattice.
Bottom right: mean number of sites in the largest cluster at p_c against L, on logarithmic axes,
with a line of slope 91/48.
Two inputs come from the literature, not from the simulation: p_c = 0.592746 (dotted line, and the
occupation used bottom right) and the exact fractal dimension 91/48 (slope of the solid line).
Used by content/statistical-mechanics/critical-phenomena/percolation.md.

Writes a small hand-built SVG next to this script (under a minute, fixed seed).
Run: python figures/statistical-mechanics/critical-phenomena/site-percolation.py
"""
from math import log
from pathlib import Path

import numpy as np
from scipy.ndimage import label

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
PC = 0.592746        # literature value of the site threshold
D_EXACT = 91 / 48    # literature value (exact) of the fractal dimension
SPAN_RUNS = ((16, 6000, GREEN, "2 4"), (64, 1500, BLUE, "7 4"), (256, 1000, RED, ""))
MASS_RUNS = ((32, 40000), (64, 20000), (128, 8000), (256, 3000), (512, 1500))
P_LO, P_HI = 0.5, 0.7
SIDE, CELL = 40, 4.6
W, H, TOP, Y0, Y1 = 660, 480, 28, 430, 262
L, R, PW = 56, 398, 240

rng = np.random.default_rng(11)


def clusters(occupied):
    """Labels of the clusters (nearest neighbours) and the number of sites of each."""
    lab, _ = label(occupied)
    size = np.bincount(lab.ravel())
    size[0] = 0
    return lab, size


def spans(lab):
    both = np.intersect1d(lab[0], lab[-1])
    return bool((both > 0).any())


def runs(mask):
    """SVG path (in lattice units) of horizontal strokes covering the sites of mask."""
    d = []
    for row, line in enumerate(mask):
        edge = np.flatnonzero(np.diff(np.concatenate([[0], line.astype(int), [0]])))
        for a, b in zip(edge[::2], edge[1::2]):
            d.append(f"M{a} {row}h{b - a}")
    return "".join(d)


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# --- Top: the same random lattice at three occupation probabilities ---
u = rng.random((SIDE, SIDE))
for x0, p in zip((26, 238, 450), (0.50, 0.60, 0.70)):
    lab, size = clusters(u < p)
    big = lab == size.argmax()
    print(f"p = {p}: occupied {(u < p).mean():.3f}, largest cluster {size.max()} of {SIDE ** 2}, spans: {spans(lab)}")
    out.append(f'<g transform="translate({x0} {TOP}) scale({CELL})" fill="none">'
               f'<g transform="translate(0 .5)"><path d="{runs((lab > 0) & ~big)}" stroke="#cdbfae"/>'
               f'<path d="{runs(big)}" stroke="{BLUE}"/></g>'
               f'<path d="M0 0h{SIDE}v{SIDE}h-{SIDE}z" stroke="{INK}" stroke-width=".2"/></g>')
    out.append(text(x0 + SIDE * CELL / 2, 18, f"p = {p:.2f}", anchor="middle"))

# --- Bottom: axes ---
S_LO, S_HI = 24, 700


def xl(p):
    return L + (p - P_LO) / (P_HI - P_LO) * PW


def yl(q):
    return Y0 - q * (Y0 - Y1)


def xr(side):
    return R + log(side / S_LO) / log(S_HI / S_LO) * PW


def yr(m):
    return Y0 - log(m / 1e2) / log(3e3) * (Y0 - Y1)


path = f"M{L} {Y1}V{Y0}h{PW}M{R} {Y1}V{Y0}h{PW}"
path += "".join(f"M{xl(.5 + .05 * i):.1f} {Y0}v5" for i in range(5))
path += "".join(f"M{L} {yl(i / 2):.1f}h-5" for i in range(3))
path += "".join(f"M{xr(s):.1f} {Y0}v5" for s, _ in MASS_RUNS)
path += "".join(f"M{R} {yr(10 ** i):.1f}h-5" for i in range(2, 6))
out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{xl(PC):.1f} {Y1}V{Y0}" stroke="{INK}" stroke-dasharray="1 3"/>')

# --- Bottom left: spanning probability ---
ps = np.linspace(P_LO, P_HI, 401)     # fine steps for the width; every tenth point is drawn
for i, (side, trials, color, dash) in enumerate(SPAN_RUNS):
    count = np.zeros(len(ps))
    for _ in range(trials):
        u = rng.random((side, side))
        lo, hi = 0, len(ps)                 # spanning is monotonic in p: bisect for the threshold
        while lo < hi:
            mid = (lo + hi) // 2
            if spans(label(u < ps[mid])[0]):
                hi = mid
            else:
                lo = mid + 1
        count[lo:] += 1
    prob = count / trials
    width = np.interp(.75, prob, ps) - np.interp(.25, prob, ps)
    print(f"L = {side}: width of the rise {width:.4f}, probability at p_c {np.interp(PC, ps, prob):.3f}")
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = " ".join(f"{xl(a):.1f},{yl(b):.1f}" for a, b in zip(ps[::10], prob[::10]))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"{d}/>')
    out.append(f'<path d="M{L + 10} {Y1 + 20 + 18 * i}h26" stroke="{color}" stroke-width="2"{d}/>')
    out.append(text(L + 42, Y1 + 24 + 18 * i, f"L = {side}", color))

# --- Bottom right: largest cluster at the threshold ---
masses = []
for side, trials in MASS_RUNS:
    m = [clusters(rng.random((side, side)) < PC)[1].max() for _ in range(trials)]
    masses.append(np.mean(m))
    print(f"L = {side}: largest cluster {np.mean(m):.1f} +- {np.std(m) / trials ** .5:.1f}")
sides = [s for s, _ in MASS_RUNS]
print(f"slope {np.polyfit(np.log(sides), np.log(masses), 1)[0]:.4f}, 91/48 = {D_EXACT:.4f}; largest two: "
      f"{log(masses[-1] / masses[-2]) / log(2):.4f}")
ends = [(s, masses[-1] * (s / sides[-1]) ** D_EXACT) for s in (26, 640)]
full = [(s, PC * s * s) for s in (26, 640)]
for pts, color, dash in ((ends, RED, ""), (full, INK, ' stroke-dasharray="7 4"')):
    (a, b), (c, d) = pts
    out.append(f'<path d="M{xr(a):.1f} {yr(b):.1f}L{xr(c):.1f} {yr(d):.1f}" stroke="{color}" stroke-width="1.5"{dash}/>')
for s, m in zip(sides, masses):
    out.append(f'<circle cx="{xr(s):.1f}" cy="{yr(m):.1f}" r="4" fill="{RED}"/>')
out.append(text(xr(150), yr(2.6e3), "largest cluster,", RED))
out.append(text(xr(150), yr(2.6e3) + 16, "slope 91/48", RED))
out.append(text(xr(118), yr(4.2e4), "all occupied sites,", anchor="end"))
out.append(text(xr(118), yr(4.2e4) + 16, "slope 2", anchor="end"))

# --- Labels ---
for i in range(5):
    out.append(text(xl(.5 + .05 * i), Y0 + 18, f"{.5 + .05 * i:.2f}", anchor="middle"))
for i in range(3):
    out.append(text(L - 8, yl(i / 2) + 4, f"{i / 2:g}", anchor="end"))
for s in sides:
    out.append(text(xr(s), Y0 + 18, s, anchor="middle"))
for i in range(2, 6):
    out.append(text(R - 15, yr(10 ** i) + 5, 10, anchor="end"))
    out.append(f'<text x="{R - 14}" y="{yr(10 ** i) - 1:.1f}" font-size="9">{i}</text>')
out.append(f'<text x="{xl(PC) + 5:.1f}" y="{Y0 - 8}">p<tspan dy="3" font-size="9">c</tspan></text>')
out.append(text(L + PW / 2, Y0 + 38, "occupation probability p", anchor="middle"))
out.append(text(R + PW / 2, Y0 + 38, "lattice side L", anchor="middle"))
mid = (Y0 + Y1) / 2
out.append(f'<text transform="translate(18 {mid}) rotate(-90)" text-anchor="middle">spanning probability</text>')
out.append(f'<text transform="translate(354 {mid}) rotate(-90)" text-anchor="middle">number of sites</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
