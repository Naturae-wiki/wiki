"""Splitting of the degenerate level (1,2), (2,1) of a square box by V = v (x/L-1/2)(y/L-1/2).

Left: the two energies against v, from diagonalizing in 196 box states (solid) and from
first-order degenerate perturbation theory (dashed). Right: contours of the probability density of
the two zeroth-order states (12 + 21)/sqrt2 and (12 - 21)/sqrt2, with their nodal lines.
Used by content/quantum-mechanics/approximation-methods/degenerate-perturbation-theory.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/approximation-methods/square-box-splitting.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


class Axes:
    """A plot area: maps data to pixels and collects SVG elements."""

    def __init__(self, box, xlim, ylim):
        self.x0, self.y0, self.x1, self.y1 = box  # left, bottom, right, top in pixels
        self.xlim, self.ylim = xlim, ylim

    def px(self, x):
        a, b = self.xlim
        return self.x0 + (x - a) / (b - a) * (self.x1 - self.x0)

    def py(self, y):
        a, b = self.ylim
        return self.y0 + (y - a) / (b - a) * (self.y1 - self.y0)

    def line(self, xs, ys, color=INK, width=2, dash=""):
        pts = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in zip(xs, ys))
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')

    def frame(self, xt, yt, xlabel, ylabel, fmt="{:g}"):
        d = f"M{self.x0} {self.y1}V{self.y0}H{self.x1}"
        d += "".join(f"M{self.px(x):.1f} {self.y0}v4" for x in xt)
        d += "".join(f"M{self.x0} {self.py(y):.1f}h-4" for y in yt)
        out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
        for x in xt:
            text(self.px(x), self.y0 + 17, f"{x:g}".replace("-", "−"), "middle")
        for y in yt:
            text(self.x0 - 7, self.py(y) + 4, fmt.format(y).replace("-", "−"), "end")
        text((self.x0 + self.x1) / 2, self.y0 + 36, xlabel, "middle")
        out.append(f'<text transform="translate({self.x0 - 42} {(self.y0 + self.y1) / 2:.0f}) '
                   f'rotate(-90)" text-anchor="middle">{ylabel}</text>')


def text(x, y, s, anchor="start", color=INK, size=12):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def key(x, y, s, color=INK, dash="", width=2):
    """Legend entry: a short line sample followed by its label."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {y - 4}h28" stroke="{color}" stroke-width="{width}"{d}/>')
    text(x + 34, y, s)


W, H = 680, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

E1 = 0.376030  # eV, hbar^2 pi^2 / (2 m L^2) for an electron with L = 1 nm
N = 14
n = np.arange(1, N + 1)
A, B = np.meshgrid(n, n, indexing="ij")
with np.errstate(divide="ignore", invalid="ignore"):  # <m| x/L - 1/2 |n>
    X = np.where((A + B) % 2 == 1, -8 * A * B / (np.pi**2 * (A**2 - B**2) ** 2.0), 0.0)
H0 = np.diag((E1 * (A**2 + B**2)).ravel())
XY = np.kron(X, X)
slope = X[0, 1] ** 2

# --- Left: energies ---
ax = Axes((66, 256, 320, 26), (0, 5), (1.68, 2.08))
ls = np.linspace(0, 5, 11)
ev = np.array([np.linalg.eigvalsh(H0 + lam * XY)[1:3] for lam in ls])
for i, sign, color in ((1, 1, RED), (0, -1, BLUE)):
    ax.line(ls, ev[:, i], color)
    ax.line([0, 5], [5 * E1, 5 * E1 + sign * slope * 5], color, 1.8, "6 4")
out.append(f'<circle cx="{ax.px(0):.1f}" cy="{ax.py(5 * E1):.1f}" r="4.5" fill="{INK}"/>')
ax.frame(range(6), [1.7, 1.8, 1.9, 2.0], 'strength v (eV)', "energy (eV)", "{:.1f}")
text(ax.px(2.9), ax.py(2.0), 'state +', "end", RED)
text(ax.px(2.9), ax.py(1.755), 'state −', "end", BLUE)
text(ax.px(0.35), ax.py(5 * E1) + 4, "two states at v = 0", size=11)
key(84, 36, "diagonalization")
key(84, 54, "first order", dash="6 4")

# --- Right: the two adapted states ---
PEAK = np.arctan(np.sqrt(2)) / np.pi  # each density has two maxima on a diagonal of the box


def density(x, y, sign):
    """Probability density of state + or -, up to a constant."""
    s = np.sin(np.pi * x) * np.sin(np.pi * y)
    return (s * (np.cos(np.pi * y) + sign * np.cos(np.pi * x))) ** 2


def contour(cx, cy, sign, level):
    """Closed curve around the maximum (cx, cy) where density = level * maximum, by bisection."""
    pts = []
    for ang in np.linspace(0, 2 * np.pi, 40, endpoint=False):
        lo, hi = 0.0, 0.02
        f = lambda r: density(cx + r * np.cos(ang), cy + r * np.sin(ang), sign)
        target = level * density(cx, cy, sign)
        while f(hi) > target:
            hi += 0.02
        for _ in range(30):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) > target else (lo, mid)
        pts.append((cx + lo * np.cos(ang), cy + lo * np.sin(ang)))
    return pts


for left, sign, color, name in ((368, 1, RED, "+"), (532, -1, BLUE, "−")):
    q = Axes((left, 206, left + 136, 70), (0, 1), (0, 1))
    for level, op in ((0.1, 0.16), (0.4, 0.28), (0.75, 0.5)):
        d = ""
        for cx in (PEAK, 1 - PEAK):
            loop = contour(cx, cx if sign > 0 else 1 - cx, sign, level)
            d += "M" + "L".join(f"{q.px(a):.1f} {q.py(b):.1f}" for a, b in loop) + "Z"
        out.append(f'<path d="{d}" fill="{color}" fill-opacity="{op}" stroke="{color}"/>')
    ends = (0, 136) if sign > 0 else (136, 0)
    out.append(f'<path d="M{left} {70 + ends[0]}L{left + 136} {70 + ends[1]}" stroke="{INK}" '
               'stroke-dasharray="5 4"/>')
    out.append(f'<rect x="{left}" y="70" width="136" height="136" fill="none" stroke="{INK}"/>')
    text(left + 68, 40, f"state {name}", "middle", color, 13)
    text(left + 68, 58, "energy raised" if sign > 0 else "energy lowered", "middle", size=11)
    text(left + 68, 223, 'x from 0 to L', "middle", size=11)
text(520, 256, "dashed: nodal line, where the density is zero", "middle", size=11)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
