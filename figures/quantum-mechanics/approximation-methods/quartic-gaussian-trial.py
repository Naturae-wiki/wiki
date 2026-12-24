"""Variational treatment of H = p^2/2m + g x^4 with a Gaussian trial state of width s.

Units: energy E_u = (hbar^4 g / m^2)^(1/3), length l_u = (hbar^2 / (m g))^(1/6).
Left: mean energy of the trial state against its width, with its kinetic and potential parts and
the numerical ground energy. Right: best Gaussian and numerical ground-state wave function.
Used by content/quantum-mechanics/approximation-methods/variational-method.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/approximation-methods/quartic-gaussian-trial.py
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

# Numerical ground state: diagonalize in 120 of 160 harmonic-oscillator states (frequency w).
N, w = 160, 2.0
a = np.diag(np.sqrt(np.arange(1, N)), 1)
x = (a + a.T) / np.sqrt(2 * w)
p2 = -w * (a - a.T) @ (a - a.T) / 2
vals, vecs = np.linalg.eigh((p2 / 2 + x @ x @ x @ x)[:120, :120])
e_num = vals[0]
xs = np.linspace(-1.8, 1.8, 73)
h = [(w / np.pi) ** 0.25 * np.exp(-w * xs**2 / 2)]
h.append(np.sqrt(2 * w) * xs * h[0])
for k in range(1, 119):
    h.append(np.sqrt(2 * w / (k + 1)) * xs * h[k] - np.sqrt(k / (k + 1)) * h[k - 1])
psi = vecs[:, 0] @ np.array(h)
psi *= np.sign(psi[36])

# --- Left: energy against width s = Delta x ---
s = np.linspace(0.2, 0.75, 56)
s_best = 48 ** (-1 / 6)
kin, pot = 1 / (8 * s**2), 3 * s**4
ax = Axes((66, 256, 322, 26), (0.2, 0.75), (0, 1.6))
for ys, color, dash in ((kin, BLUE, "7 4"), (pot, GREEN, "2 4"), (kin + pot, INK, "")):
    keep = ys <= 1.6
    ax.line(s[keep], ys[keep], color, 2, dash)
ax.line([0.2, 0.75], [e_num, e_num], RED, 1.5, "9 3 2 3")
best = 1 / (8 * s_best**2) + 3 * s_best**4
out.append(f'<circle cx="{ax.px(s_best):.1f}" cy="{ax.py(best):.1f}" r="4.5" fill="{INK}"/>')
ax.frame([0.2, 0.3, 0.4, 0.5, 0.6, 0.7], [0, 0.5, 1, 1.5], 'width s / ℓ',
         'energy / ε')
text(ax.px(0.415), ax.py(1.18), 'E(s)')
text(ax.px(0.62), ax.py(0.18), "kinetic", "start", BLUE)
text(ax.px(0.205), ax.py(0.08), "potential", "start", GREEN)
text(ax.px(0.21), ax.py(0.56), "true ground energy", "start", RED, 11)

# --- Right: wave functions ---
bx = Axes((398, 256, 664, 26), (-1.8, 1.8), (0, 1.15))
bx.line(xs, psi, RED)
g = (2 * np.pi * s_best**2) ** -0.25 * np.exp(-(xs**2) / (4 * s_best**2))
bx.line(xs, g, INK, 2, "6 4")
bx.frame([-1, 0, 1], [0, 0.5, 1], 'position x / ℓ', "wave function × √ℓ")
key(544, 46, "best Gaussian", INK, "6 4")
key(544, 64, "numerical", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
