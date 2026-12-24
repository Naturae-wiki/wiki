"""Folding and unfolding a two-peak spectrum with a Gaussian resolution of one bin width.

Left: true and folded expectations and one simulated data set (fixed seed).
Right: direct inversion of the response matrix and eight steps of iterative unfolding.
Used by content/experimental-methods/statistics-for-physics/unfolding.md.
Writes a small hand-built SVG next to this script.
"""
from math import erf, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H, N = 660, 330, 16

c = np.arange(N) + 0.5
mu = 900 * np.exp(-(c - 5) ** 2 / 2 / 1.7 ** 2) + 500 * np.exp(-(c - 11) ** 2 / 2 / 1.4 ** 2)
sub = np.arange(40) / 40 + 0.0125                    # points inside a true bin


def cdf(x):
    return 0.5 * (1 + erf(x / sqrt(2)))


R = np.array([[np.mean([cdf(i + 1 - j - s) - cdf(i - j - s) for s in sub])
               for j in range(N)] for i in range(N)])
nu = R @ mu
n = np.random.default_rng(0).poisson(nu)
inv = np.linalg.solve(R, n)
it = np.full(N, n.sum() / N)
for _ in range(8):
    it = it / R.sum(0) * (R.T @ (n / (R @ it)))


def panel(x0, w, lo, hi, step, title):
    X = lambda x: x0 + w * x / N
    Y = lambda v: 272 - 232 * (v - lo) / (hi - lo)
    s = (f'<path d="M{x0} 40V272M{x0} {Y(0):.1f}H{x0 + w}" fill="none" stroke="{INK}"/>'
         f'<text x="{x0 + w / 2}" y="24" text-anchor="middle" font-weight="bold">{title}</text>'
         f'<text x="{x0 + w / 2}" y="312" text-anchor="middle">bin</text>')
    for v in range(lo, hi + 1, step):
        lab = str(v).replace("-", "−")
        s += (f'<path d="M{x0} {Y(v):.1f}h-4" stroke="{INK}"/>'
              f'<text x="{x0 - 7}" y="{Y(v) + 5:.1f}" text-anchor="end">{lab}</text>')
    for b in (1, 4, 8, 12, 16):
        s += f'<text x="{X(b - .5):.1f}" y="291" text-anchor="middle">{b}</text>'
    return X, Y, s


def steps(X, Y, v, style):
    d = f"M{X(0):.1f} {Y(0):.1f}" + "".join(f"V{Y(a):.1f}H{X(i + 1):.1f}" for i, a in enumerate(v))
    return f'<path d="{d}V{Y(0):.1f}" fill="none" {style}/>'


def dots(X, Y, v, col):
    return "".join(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="3.6" fill="{col}"/>'
                   for a, b in zip(c, v))


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
TRUE = f'stroke="{INK}" stroke-width="1.8"'
X, Y, s = panel(48, 262, 0, 1000, 200, "events per bin: measured")
o += [s, steps(X, Y, mu, TRUE), steps(X, Y, nu, f'stroke="{BLUE}" stroke-width="1.8" '
                                      'stroke-dasharray="5 3"'), dots(X, Y, n, BLUE)]
o.append(f'<path d="M190 58h26" {TRUE}/><text x="222" y="62">true</text>'
         f'<path d="M190 78h26" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="5 3"/>'
         f'<text x="222" y="82">after blurring</text>'
         f'<circle cx="203" cy="98" r="3.6" fill="{BLUE}"/><text x="222" y="102">observed</text>')
X, Y, s = panel(388, 262, -600, 1400, 200, "events per bin: unfolded")
pts = [(X(a), Y(b)) for a, b in zip(c, inv)]
o += [s, steps(X, Y, mu, TRUE),
      '<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
      + f'" fill="none" stroke="{RED}" stroke-width="1"/>',
      '<path d="' + "".join(f"M{a - 4:.1f} {b - 4:.1f}l8 8m0 -8l-8 8" for a, b in pts)
      + f'" stroke="{RED}" stroke-width="2"/>', dots(X, Y, it, BLUE)]
o.append(f'<path d="M530 46l8 8m0 -8l-8 8" stroke="{RED}" stroke-width="2"/>'
         f'<text x="546" y="55">inversion</text><circle cx="534" cy="70" r="3.6" fill="{BLUE}"/>'
         f'<text x="546" y="75">8 iterations</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
