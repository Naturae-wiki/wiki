"""Vortex pair and helicity modulus of the two-dimensional XY model.

Left: arrows of a vortex and an antivortex, angle field theta = arg(z - z1) - arg(z - z2) + pi/2.
Right: helicity modulus (stiffness) of the XY model on square lattices of side 8, 16 and 32 from
Monte Carlo (Metropolis and overrelaxation sweeps), with the line 2kT/pi of the universal jump.
Takes about half a minute.
Used by content/statistical-mechanics/critical-phenomena/bkt-transition.md.

Run: python figures/statistical-mechanics/critical-phenomena/xy-vortices-and-stiffness.py
"""
from math import atan2, cos, pi, sin
from pathlib import Path

import numpy as np


INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


class Plot:
    """One pair of axes: maps data to pixels and collects SVG elements."""

    def __init__(self, box, xr, yr):
        self.x0, self.y0, self.x1, self.y1 = box  # left, bottom, right, top in pixels
        self.xr, self.yr = xr, yr
        self.out = [f'<path d="M{self.x0} {self.y1}V{self.y0}H{self.x1}" fill="none" stroke="{INK}"/>']

    def px(self, x):
        return self.x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.x1 - self.x0)

    def py(self, y):
        return self.y0 - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.y0 - self.y1)

    def text(self, x, y, s, anchor="start", color=INK, extra=""):
        self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')

    def ticks(self, xs, ys, xlabel, ylabel):
        for v, s in xs:
            self.out.append(f'<path d="M{self.px(v):.1f} {self.y0}v4" stroke="{INK}"/>')
            self.text(self.px(v), self.y0 + 17, s, "middle")
        for v, s in ys:
            self.out.append(f'<path d="M{self.x0} {self.py(v):.1f}h-4" stroke="{INK}"/>')
            self.text(self.x0 - 7, self.py(v) + 4, s, "end")
        self.text((self.x0 + self.x1) / 2, self.y0 + 36, xlabel, "middle")
        x, y = self.x0 - 38, (self.y0 + self.y1) / 2
        self.out.append(f'<text transform="translate({x} {y:.0f}) rotate(-90)" text-anchor="middle">{ylabel}</text>')

    def line(self, pts, color=INK, dash="", width=2):
        p = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in pts)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')

    def key(self, x, y, s, color, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<path d="M{x} {y}h26" stroke="{color}" stroke-width="2"{d}/>')
        self.text(x + 32, y + 4, s, color=color)


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def save(plots, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12">')
    body = "\n".join(e for p in plots for e in p.out)
    Path(__file__).with_suffix(".svg").write_text(f"{head}\n{body}\n</svg>\n", encoding="utf-8")


def modulus(side, temps, sweeps=6000, seed=7):
    """Helicity modulus / J for all temperatures (units J/k) at once; checkerboard updates."""
    rng = np.random.default_rng(seed + side)
    t = np.asarray(temps)[:, None, None]
    s = np.ones((len(temps), side, side), complex)
    parity = np.indices((side, side)).sum(0) % 2
    cs, sn2, n = 0, 0, 0
    for k in range(sweeps):
        for color in (0, 1, 0, 1, 0, 1):
            h = np.roll(s, 1, 1) + np.roll(s, -1, 1) + np.roll(s, 1, 2) + np.roll(s, -1, 2)
            h = np.where(h == 0, 1, h)
            s = np.where(parity == color, h / h.conj() * s.conj(), s)   # reflect about the local field
        for color in (0, 1):
            h = np.roll(s, 1, 1) + np.roll(s, -1, 1) + np.roll(s, 1, 2) + np.roll(s, -1, 2)
            new = s * np.exp(2.4j * (rng.random(s.shape) - 0.5))
            gain = ((new - s) * h.conj()).real
            s = np.where((parity == color) & (rng.random(s.shape) < np.exp(np.minimum(gain / t, 0))), new, s)
        s /= np.abs(s)
        if k >= sweeps // 6:
            for axis in (1, 2):
                bond = s * np.roll(s, 1, axis).conj()
                cs, sn2, n = cs + bond.real.sum((1, 2)), sn2 + bond.imag.sum((1, 2)) ** 2, n + 1
    return (cs / n - sn2 / n / np.asarray(temps)) / side**2


a = Plot((20, 250, 280, 24), (-5, 5), (-4.35, 4.35))
a.out = []
path = ""
for i in range(12):
    for j in range(10):
        x, y = (i - 5.5) * 0.86, (j - 4.5) * 0.86
        th = atan2(y, x + 2.15) - atan2(y, x - 2.15) + pi / 2
        px, py, dx, dy = a.px(x), a.py(y), 8 * cos(th), -8 * sin(th)
        path += f"M{px - dx:.1f} {py - dy:.1f}L{px + dx:.1f} {py + dy:.1f}"
        for turn in (0.45, -0.45):
            ux, uy = -5.5 * cos(th + turn), 5.5 * sin(th + turn)
            path += f"M{px + dx:.1f} {py + dy:.1f}l{ux:.1f} {uy:.1f}"
a.out.append(f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
for x, color, sign in ((-2.15, RED, "+"), (2.15, BLUE, "−")):
    a.out.append(f'<circle cx="{a.px(x):.1f}" cy="{a.py(0):.1f}" r="8" fill="white" stroke="{color}" stroke-width="2"/>')
    a.text(a.px(x), a.py(0) + 4.5, sign, "middle", color)
a.text(a.px(-2.15), 268, "vortex", "middle", RED)
a.text(a.px(2.15), 268, "antivortex", "middle", BLUE)

TEMPS = [0.1, 0.3, 0.5, 0.6, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1, 1.2, 1.3, 1.4]
b = Plot((390, 250, 645, 24), (0, 1.4), (0, 1.05))
b.ticks([(t, f"{t:g}") for t in (0, 0.4, 0.8, 1.2)], [(y, f"{y:g}") for y in (0, 0.5, 1)],
        "kT / J",
        "stiffness Υ / J")
b.line([(0, 0), (1.4, 2.8 / pi)], INK, "2 4")
b.out.append(f'<path d="M{b.px(0.893):.1f} 250V24" stroke="{INK}" stroke-dasharray="1 3"/>')
b.text(b.px(0.893) + 5, 36, "0.893")
for side, color, dash in ((8, GREEN, "7 4"), (16, BLUE, "10 3 2 3"), (32, RED, "")):
    ups = modulus(side, TEMPS)
    print(side, " ".join(f"{t:g}:{u:.3f}" for t, u in zip(TEMPS, ups)))
    b.line(list(zip(TEMPS, ups)), color, dash)
    b.key(402, {8: 108, 16: 126, 32: 144}[side], f'side {side}', color, dash)
b.text(b.px(1.13), b.py(0.84), "2kT/π", "end")
save([a, b], 660, 296)
