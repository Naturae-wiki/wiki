"""Linear response of a bead held in a harmonic trap in water.

Radius 0.50 um, friction 8.4e-9 kg/s, trap stiffness 1e-5 N/m, 298 K, overdamped. Left: mean
displacement when a force of 50 fN acts for 3 ms, from the response function and from the average
of 100,000 simulated noisy beads. Right: real and imaginary part of the susceptibility.
Used by content/statistical-mechanics/stochastic-and-nonequilibrium-processes/linear-response.md.

Run: python figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/trapped-bead-response.py
"""
from math import exp, log10, pi, sqrt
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



KT, K, G = 1.380649e-23 * 298, 1e-5, 6 * pi * 8.9e-4 * 0.5e-6
F0, T_ON, T_R = 50e-15, 3.0, 1e3 * G / K         # newtons, ms, ms


def mean(t):
    """Mean displacement in nm at time t (ms): superposed responses to the force."""
    def step(s):
        return 1 - exp(-s / T_R) if s > 0 else 0.0
    return 1e9 * F0 / K * (step(t) - step(t - T_ON))


def simulate(n=100_000, dt=0.05, seed=4):
    """Average over n beads of the overdamped Langevin equation, exact update for each step."""
    rng = np.random.default_rng(seed)
    s = 1e9 * sqrt(KT / K)
    x, c, out = rng.normal(size=n) * s, exp(-dt / T_R), []
    for i in range(round(7 / dt) + 1):
        t = i * dt
        if i % 8 == 0:
            out.append((t, x.mean()))
        target = 1e9 * F0 / K if t < T_ON - 1e-9 else 0.0
        x = target + (x - target) * c + s * sqrt(1 - c * c) * rng.normal(size=n)
    return out


a = Plot((56, 250, 310, 24), (-0.8, 7), (-0.8, 7))
a.out = [f'<rect x="{a.px(0):.1f}" y="24" width="{a.px(T_ON) - a.px(0):.1f}" height="226" fill="#e9e4dc"/>'] + a.out
a.ticks([(t, str(t)) for t in range(0, 7, 2)], [(y, str(y)) for y in range(0, 7, 2)],
        'time t (ms)', "mean displacement (nm)")
a.line([(i / 20, mean(i / 20)) for i in range(-16, 141)], INK)
for t, x in simulate():
    a.out.append(f'<circle cx="{a.px(t):.1f}" cy="{a.py(x):.1f}" r="3" fill="white" stroke="{RED}" stroke-width="1.5"/>')
a.text(a.px(1.5), 40, "force on", "middle")
a.key(190, 36, "linear response", INK)
a.out.append(f'<circle cx="203" cy="56" r="3" fill="white" stroke="{RED}" stroke-width="1.5"/>')
a.text(222, 60, "simulation", color=RED)

FC = K / (2 * pi * G)
b = Plot((400, 250, 640, 24), (0, 4), (0, 1.15))
b.ticks([(i, s) for i, s in enumerate(("1", "10", "100", "1000", "10⁴"))],
        [(y, f"{y:g}") for y in (0, 0.5, 1)], "frequency (Hz)", 'susceptibility × trap stiffness')
grid = [i / 20 for i in range(81)]
b.out.append(f'<path d="M{b.px(log10(FC)):.1f} 250V24" stroke="{INK}" stroke-dasharray="1 3"/>')
b.line([(x, 1 / (1 + (10**x / FC) ** 2)) for x in grid], BLUE)
b.line([(x, 10**x / FC / (1 + (10**x / FC) ** 2)) for x in grid], RED, "7 4")
b.text(b.px(log10(FC)) + 6, 36, "190 Hz")
b.key(566, 62, 'real, χ′', BLUE)
b.key(566, 82, 'imag., χ″', RED, "7 4")
save([a, b], 660, 296)
