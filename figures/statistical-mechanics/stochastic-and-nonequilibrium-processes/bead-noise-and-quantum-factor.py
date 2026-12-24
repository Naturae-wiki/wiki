"""Two checks of the fluctuation-dissipation theorem.

Left: power spectrum of a bead in a harmonic trap in water (friction 8.39e-9 kg/s, stiffness
1e-5 N/m, 298 K), from simulated force-free motion and from the dissipative part of the
susceptibility. Right: mean energy of an oscillator, which is the quantum factor
(hbar w / 2) coth(hbar w / 2kT), with its classical and zero-point limits.
Used by content/statistical-mechanics/stochastic-and-nonequilibrium-processes/fluctuation-dissipation-theorem.md.

Run: python figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/bead-noise-and-quantum-factor.py
"""
from math import exp, log10, pi, sqrt, tanh
from pathlib import Path

import numpy as np
from scipy.signal import lfilter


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


KT, K, G = 1.380649e-23 * 298, 1e-5, 6 * pi * 8.9e-4 * 0.5e-6


def psd(f):
    """One-sided spectrum 4 kT chi''/w of the position, in nm^2/Hz; f in Hz."""
    w = 2 * pi * f
    chi2 = w * G / (K**2 + (w * G) ** 2)
    return 1e18 * 4 * KT * chi2 / w


def simulate(dt=1e-5, n=2**16, records=200, seed=3):
    """Averaged periodogram of force-free overdamped Langevin motion (exact update)."""
    rng = np.random.default_rng(seed)
    c, s = exp(-dt * K / G), 1e9 * sqrt(KT / K)
    total = 0
    for _ in range(records):
        noise = s * sqrt(1 - c * c) * rng.normal(size=n)
        noise[0] = s * rng.normal()                # start in equilibrium
        x = lfilter([1], [1, -c], noise)
        total = total + 2 * dt / n * np.abs(np.fft.rfft(x)) ** 2
    f = np.fft.rfftfreq(n, dt)
    edges = np.logspace(1, 4, 16)
    return [(sqrt(a * b), (total / records)[(f >= a) & (f < b)].mean()) for a, b in zip(edges, edges[1:])]


a = Plot((62, 250, 310, 24), (1, 4), (-3.6, 0.5))
a.ticks([(i, s) for i, s in enumerate(("10", "100", "1000", "10⁴"), 1)],
        [(-3, "10⁻³"), (-2, "10⁻²"), (-1, "0.1"), (0, "1")], "frequency (Hz)", "position noise (nm²/Hz)")
FC = K / (2 * pi * G)
a.out.append(f'<path d="M{a.px(log10(FC)):.1f} 250V24" stroke="{INK}" stroke-dasharray="1 3"/>')
a.text(a.px(log10(FC)) + 6, 36, f"{FC:.0f} Hz")
a.line([(1 + i / 20, log10(psd(10 ** (1 + i / 20)))) for i in range(61)], BLUE)
for f, y in simulate():
    print(f"{f:8.1f} Hz  simulated/theory {y / psd(f):.3f}")
    a.out.append(f'<circle cx="{a.px(log10(f)):.1f}" cy="{a.py(log10(y)):.1f}" r="3.5" fill="white" '
                 f'stroke="{RED}" stroke-width="1.5"/>')
a.key(206, 54, "from dissipation", BLUE)
a.out.append(f'<circle cx="219" cy="72" r="3.5" fill="white" stroke="{RED}" stroke-width="1.5"/>')
a.text(238, 76, "simulated noise", color=RED)

b = Plot((400, 250, 640, 24), (0, 6), (0, 3.2))
b.ticks([(i, str(i)) for i in range(0, 7)], [(i, str(i)) for i in range(4)],
        "ħω / kT",
        "mean energy / thermal energy")
b.line([(0, 1), (6, 1)], RED, "7 4")
b.line([(0, 0), (6, 3)], GREEN, "2 4")
b.line([(0, 1)] + [(i / 20, i / 40 / tanh(i / 40)) for i in range(1, 121)], BLUE)
b.key(412, 40, "quantum", BLUE)
b.key(412, 60, "classical", RED, "7 4")
b.key(412, 80, "zero-point only", GREEN, "2 4")
save([a, b], 660, 296)
