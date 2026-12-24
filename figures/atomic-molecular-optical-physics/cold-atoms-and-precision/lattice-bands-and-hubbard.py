"""Atoms in an optical lattice V0 sin^2(kz).

Left: the three lowest energy bands for depths of 2 and 10 recoil energies, from the exact band
matrix. Right: hopping energy J and on-site interaction U of rubidium-87 in a cubic lattice with
1064 nm light (scattering length 5.3 nm), from the exact Wannier functions, and the depth at which
U/J = 29.34. Used by content/atomic-molecular-optical-physics/cold-atoms-and-precision/optical-lattices.md.
Run: python figures/atomic-molecular-optical-physics/cold-atoms-and-precision/lattice-bands-and-hubbard.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import h, hbar
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
OUT = []


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
    """Label; box > 0 puts a white rectangle of that width behind it."""
    if box:
        x0 = x - {"start": 0, "middle": box / 2, "end": box}[anchor] - 2
        OUT.append(f'<rect x="{x0:.1f}" y="{y - size:.1f}" width="{box + 4}" height="{size + 4}" fill="#fff"/>')
    OUT.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>')


def line(d, color=INK, width=1.0, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    OUT.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


class Axes:
    """A plot frame: maps data to pixels and draws the axes with their ticks."""

    def __init__(self, box, xlim, ylim, xticks, yticks, xlabel, ylabel):
        self.box, self.xlim, self.ylim = box, xlim, ylim
        left, top, right, bottom = box
        line(f"M{left} {top}V{bottom}H{right}")
        for v, s in xticks:
            line(f"M{self.x(v):.1f} {bottom}v4")
            text(self.x(v), bottom + 17, s, "middle")
        for v, s in yticks:
            line(f"M{left} {self.y(v):.1f}h-4")
            text(left - 7, self.y(v) + 4, s, "end")
        text((left + right) / 2, bottom + 36, xlabel, "middle")
        OUT.append(f'<text transform="translate({left - 42} {(top + bottom) / 2:.0f}) rotate(-90)" '
                   f'text-anchor="middle">{ylabel}</text>')

    def x(self, v):
        return self.box[0] + (v - self.xlim[0]) / (self.xlim[1] - self.xlim[0]) * (self.box[2] - self.box[0])

    def y(self, v):
        return self.box[3] - (v - self.ylim[0]) / (self.ylim[1] - self.ylim[0]) * (self.box[3] - self.box[1])

    def curve(self, xs, ys, color, dash="", width=2):
        line("M" + "L".join(f"{self.x(a):.1f} {self.y(b):.1f}" for a, b in zip(xs, ys)), color, width, dash)


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
            'stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *OUT, "</svg>"]) + "\n", encoding="utf-8")

MASS, A, LAM = 1.443161e-25, 5.3e-9, 1064e-9
KL = 2 * np.pi / LAM
ER = (hbar * KL)**2 / (2 * MASS)
ELL = np.arange(-8, 9)


def solve(s, q):
    """Bands (in E_r) and plane-wave amplitudes at depth s E_r and quasimomentum q (units of k)."""
    off = np.full(len(ELL) - 1, -s / 4)
    return np.linalg.eigh(np.diag((2 * ELL + q)**2 + s / 2) + np.diag(off, 1) + np.diag(off, -1))


def hopping(s, n=60):
    q = (2 * np.arange(n) + 1) / n - 1
    return -np.mean([solve(s, a)[0][0] * np.cos(np.pi * a) for a in q])


def onsite(s, n=24):
    """U in E_r: (4 pi hbar^2 a/m) times the cube of the integral of w^4."""
    x = np.linspace(-6, 6, 2401)  # in units of the lattice spacing
    w = 0
    for q in (2 * np.arange(n) + 1) / n - 1:
        c = solve(s, q)[1][:, 0]
        w = w + (np.exp(1j * np.pi * np.outer(x, 2 * ELL + q)) @ (c * np.sign(c.sum()))).real
    dx = x[1] - x[0]
    w2 = w**2 / (np.sum(w**2) * dx)
    return 4 * np.pi * hbar**2 * A / MASS * (np.sum(w2**2) * dx / (LAM / 2))**3 / ER


ax = Axes((58, 40, 318, 262), (-1, 1), (0, 12), [(v, f"{v:g}".replace("-", "−")) for v in (-1, -0.5, 0, 0.5, 1)],
          [(v, str(v)) for v in (0, 2, 4, 6, 8, 10, 12)], "quasimomentum q / k", "energy / Eᵣ")
q = np.linspace(-1, 1, 61)
for s, color, dash, x0 in ((2, BLUE, "7 4", 58), (10, RED, "", 188)):
    e = np.array([solve(s, a)[0][:3] for a in q])
    for n in range(3):
        keep = e[:, n] <= 12
        if keep.all():
            ax.curve(q, e[:, n], color, dash)
        else:  # the third band leaves the plot: draw the two parts that fit
            for side in (q <= 0, q >= 0):
                part = keep & side
                if part.any():
                    ax.curve(q[part], e[part, n], color, dash)
    line(f"M{x0} 18h24", color, 2, dash)
    text(x0 + 29, 22, f"depth {s} Eᵣ", color=color)

ax = Axes((420, 40, 660, 262), (2, 20), (0, 3.3), [(v, str(v)) for v in (2, 5, 10, 15, 20)],
          [(0, "1"), (1, "10"), (2, "100"), (3, "1000")], "lattice depth V₀ / Eᵣ", "energy / h (Hz)")
s = np.linspace(2, 20, 37)
ax.curve(s, np.log10([onsite(a) * ER / h for a in s]), RED)
ax.curve(s, np.log10([hopping(a) * ER / h for a in s]), BLUE, "7 4")
sc = brentq(lambda a: onsite(a) / hopping(a) - 29.34, 8, 18)
print("transition depth", sc)
line(f"M{ax.x(sc):.1f} 40V262", INK, 1, "2 3")
text(ax.x(sc) - 6, 254, "superfluid", "end")
text(ax.x(sc) + 6, 254, "Mott")
line("M424 18h24", RED, 2)
text(453, 22, "interaction U", color=RED)
line("M552 18h24", BLUE, 2, "7 4")
text(581, 22, "hopping J", color=BLUE)
save(680, 306)
