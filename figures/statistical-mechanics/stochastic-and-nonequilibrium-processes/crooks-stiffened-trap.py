"""Work distributions for a bead in a harmonic trap whose stiffness is changed in a finite time.

The stiffness grows linearly by a factor of four in one relaxation time of the soft trap (forward) or
decreases back (reverse), each starting in equilibrium. Overdamped motion, 400,000 repetitions each.
Left: distribution of the work W forward and of -W reverse; they cross at the free-energy difference
kT ln 2. Right: logarithm of their ratio, compared with the line of the Crooks relation.
Used by content/statistical-mechanics/stochastic-and-nonequilibrium-processes/fluctuation-theorems.md.

Run: python figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/crooks-stiffened-trap.py
"""
from math import log, sqrt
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


DF = log(2)                                        # free-energy difference in units of kT


def work(k0, k1, n=400_000, steps=400, seed=1):
    """Work in kT; lengths in sqrt(kT/k_soft), time in gamma/k_soft, total time 1.

    Alternate a jump of the stiffness (work) and exact relaxation at fixed stiffness (heat)."""
    rng = np.random.default_rng(seed)
    x, w = rng.normal(size=n) / sqrt(k0), np.zeros(n)
    ks = np.linspace(k0, k1, steps + 1)
    for a, b in zip(ks, ks[1:]):
        w += 0.5 * (b - a) * x * x
        c = np.exp(-b / steps)
        x = c * x + np.sqrt((1 - c * c) / b) * rng.normal(size=n)
    return w


wf, wr = work(1, 4), work(4, 1, seed=2)
print(f"<W>F = {wf.mean():.4f}, <W>R = {wr.mean():.4f}, dF = {DF:.4f}")
print(f"Jarzynski: forward {-log(np.exp(-wf).mean()):.4f}, reverse {-log(np.exp(-wr).mean()):.4f}")
print(f"P(W < dF) forward = {(wf < DF).mean():.4f}, sd = {wf.std():.4f}")
edges = np.arange(0, 6.01, 0.15)
mid = (edges[1:] + edges[:-1]) / 2
hf, hr = np.histogram(wf, edges)[0], np.histogram(-wr, edges)[0]
pf, pr = hf / len(wf) / 0.15, hr / len(wr) / 0.15

KT = 'kT'
a = Plot((56, 250, 310, 24), (0, 4), (0, 1.8))
a.ticks([(i, str(i)) for i in range(5)], [(y, f"{y:g}") for y in (0, 0.5, 1, 1.5)],
        f"work W / {KT}", "probability density")
a.out.append(f'<path d="M{a.px(DF):.1f} 250V24" stroke="{INK}" stroke-dasharray="1 3"/>')
a.text(a.px(DF) + 6, 36, f"ΔF = 0.693 {KT}")
ok = mid < 4
a.line(list(zip(mid[ok], pf[ok])), BLUE)
a.line(list(zip(mid[ok], pr[ok])), RED, "7 4")
a.key(172, 72, "forward, W", BLUE)
a.key(172, 92, "reverse, −W", RED, "7 4")

b = Plot((400, 250, 640, 24), (0, 4), (-1, 3.5))
b.ticks([(i, str(i)) for i in range(5)], [(i, str(i).replace("-", "−")) for i in range(-1, 4)],
        f"work W / {KT}", "ln (forward / reverse)")
b.out.append(f'<path d="M400 {b.py(0):.1f}H640M{b.px(DF):.1f} 250V24" stroke="{INK}" stroke-dasharray="1 3"/>')
b.line([(0, -DF), (4, 4 - DF)], INK)
for x, m, n in zip(mid, hf, hr):
    if m > 50 and n > 50 and x < 4:
        b.out.append(f'<circle cx="{b.px(x):.1f}" cy="{b.py(log(m / n)):.1f}" r="3" fill="white" '
                     f'stroke="{GREEN}" stroke-width="1.5"/>')
b.key(520, 236, f"(W − ΔF) / {KT}", INK)
b.out.append(f'<circle cx="533" cy="218" r="3" fill="white" stroke="{GREEN}" stroke-width="1.5"/>')
b.text(552, 222, "simulation", color=GREEN)
save([a, b], 660, 296)
