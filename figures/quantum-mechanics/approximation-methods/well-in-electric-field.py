"""Electron in an infinite well 1 nm wide, tilted by a uniform electric field, V = v (x/L - 1/2).

Left: shifts of the two lowest energies against v = eFL, from diagonalizing the Hamiltonian in 60
well states (solid) and from second-order perturbation theory (dashed). Right: ground-state
probability density at v = 2 eV: no field, first-order state (normalized), diagonalization.
Used by content/quantum-mechanics/approximation-methods/time-independent-perturbation-theory.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/approximation-methods/well-in-electric-field.py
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

E1 = 0.376030  # eV, ground energy of the well, hbar^2 pi^2 / (2 m L^2) with L = 1 nm
N = 60
n = np.arange(1, N + 1)
A, B = np.meshgrid(n, n, indexing="ij")
with np.errstate(divide="ignore", invalid="ignore"):  # <m| x/L - 1/2 |n>
    X = np.where((A + B) % 2 == 1, -8 * A * B / (np.pi**2 * (A**2 - B**2) ** 2.0), 0.0)
E0 = E1 * n**2


def coeffs(i, v):
    """First-order admixtures of the other levels in level i."""
    gap = E0[i] - E0
    gap[i] = 1.0
    c = v * X[:, i] / gap
    c[i] = 0.0
    return c


# --- Left: energy shifts in meV ---
ax = Axes((66, 256, 316, 26), (0, 3), (-280, 100))
ax.line([0, 3], [0, 0], INK, 0.8)
vs = np.linspace(0, 3, 41)
ev = np.array([np.linalg.eigvalsh(np.diag(E0) + v * X)[:2] for v in vs])
for i, color in ((0, RED), (1, BLUE)):
    ax.line(vs, 1000 * (ev[:, i] - E0[i]), color)
    ax.line(vs, [1000 * v * X[:, i] @ coeffs(i, v) for v in vs], color, 1.8, "6 4")
ax.frame([0, 1, 2, 3], [-200, -100, 0, 100], 'field strength eFL (eV)', "energy shift (meV)")
text(ax.px(1.55), ax.py(52), 'level n = 2', "end", BLUE)
text(ax.px(1.4), ax.py(-120), 'level n = 1', "end", RED)
key(84, 218, "diagonalization")
key(84, 238, "second order", dash="6 4")

# --- Right: densities at v = 2 eV ---
bx = Axes((398, 256, 664, 26), (0, 1), (0, 3))
xs = np.linspace(0, 1, 61)
phi = np.sqrt(2) * np.sin(np.pi * np.outer(n, xs))
bx.line(xs, phi[0] ** 2, INK, 1.6, "2 4")
u = np.linalg.eigh(np.diag(E0) + 2 * X)[1][:, 0]
bx.line(xs, (u @ phi) ** 2, RED)
c = coeffs(0, 2.0)
c[0] = 1.0
bx.line(xs, (c @ phi) ** 2 / (c @ c), RED, 1.8, "6 4")
bx.frame([0, 0.5, 1], [0, 1, 2, 3], 'position x / L', 'density × L')
text(bx.px(0.5), 20, 'ground state at eFL = 2 eV', "middle")
key(532, 46, "no field", INK, "2 4", 1.6)
key(532, 64, "first order", RED, "6 4", 1.8)
key(532, 82, "diagonalization", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
