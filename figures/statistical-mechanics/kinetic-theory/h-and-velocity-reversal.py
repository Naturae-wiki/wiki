"""Boltzmann's H in a molecular dynamics simulation, with Loschmidt's velocity reversal.

1500 hard disks (covering 2% of a periodic square) start at random places with equal speeds and
random directions; every collision is computed exactly (event-driven dynamics). Left: H per disk
from the histogram of v^2. At t = 2.5 mean free times all velocities are reversed, once exactly
and once with random errors of 0.1% of the initial speed. Right: the histogram at t = 0 and just
before the reversal, with the equilibrium (Maxwell) distribution in two dimensions.
Used by content/statistical-mechanics/kinetic-theory/h-theorem.md.

Run: python figures/statistical-mechanics/kinetic-theory/h-and-velocity-reversal.py  (about 10 s)
"""
from math import exp, log, pi, sqrt
from pathlib import Path

import numpy as np

N, COVER = 1500, 0.02
L = sqrt(N * pi / 4 / COVER)                 # side of the square, in disk diameters
TAU = L * L / (N * sqrt(2 * pi))             # mean free time at equilibrium, 1 / (2 sqrt2 n d <v>)
T_REV = 2.5
WIDTH = 2 / 7                                # bin width in v^2; v^2 = 1 is the middle of a bin
SHIFTS = np.array([(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]) * L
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


class Gas:
    """Event-driven hard disks of unit diameter; for each disk keep its next collision."""

    def __init__(self, seed):
        rng = np.random.default_rng(seed)
        side = int(np.ceil(sqrt(N)))
        cells = np.stack(np.meshgrid(range(side), range(side)), -1).reshape(-1, 2)
        cells = cells[rng.permutation(side * side)[:N]]
        self.x = (cells + 0.5) * L / side + rng.uniform(-0.49, 0.49, (N, 2)) * (L / side - 1)
        angle = rng.uniform(0, 2 * pi, N)
        self.v = np.stack([np.cos(angle), np.sin(angle)], 1)
        self.t, self.collisions = 0.0, 0
        self.restart()

    def restart(self):
        self.x %= L
        self.when, self.partner = np.full(N, np.inf), np.full(N, -1)
        for i in range(N):
            self.predict(i)

    def predict(self, i):
        """Find the next collision of disk i, and tell the disks it would hit first."""
        dx = self.x - self.x[i]
        dx -= L * np.round(dx / L)
        dv = self.v - self.v[i]
        vv = (dv**2).sum(1)
        vv[i] = 1
        best = np.full(N, np.inf)
        for shift in SHIFTS:
            q = dx + shift
            b = (q * dv).sum(1)
            disc = b * b - vv * ((q * q).sum(1) - 1)
            ok = (b < 0) & (disc > 0)
            ok[i] = False
            best[ok] = np.minimum(best[ok], (-b[ok] - np.sqrt(disc[ok])) / vv[ok])
        best = np.maximum(best, 0) + self.t
        self.partner[i] = best.argmin()
        self.when[i] = best.min()
        closer = best < self.when
        closer[i] = False
        self.when[closer], self.partner[closer] = best[closer], i

    def advance(self, t):
        while True:
            i = self.when.argmin()
            t_next = min(self.when[i], t)
            self.x += self.v * (t_next - self.t)
            self.t = t_next
            if self.when[i] > t:
                return
            j = self.partner[i]
            q = self.x[j] - self.x[i]
            q -= L * np.round(q / L)
            q /= np.linalg.norm(q)
            kick = ((self.v[j] - self.v[i]) @ q) * q
            self.v[i] += kick
            self.v[j] -= kick
            self.collisions += 1
            redo = np.flatnonzero(np.isin(self.partner, (i, j)) | np.isin(np.arange(N), (i, j)))
            self.when[redo], self.partner[redo] = np.inf, -1
            for k in redo:
                self.predict(k)


def shares(v):
    """Fraction of the disks in each bin of v^2."""
    return np.bincount(((v**2).sum(1) / WIDTH).astype(int), minlength=20) / N


def h(v):
    """Integral of f ln f over velocity, per disk; each bin has the area pi * WIDTH."""
    p = shares(v)
    p = p[p > 0]
    return float((p * np.log(p / (pi * WIDTH))).sum())


def run(error, steps=20):
    gas, out, hist = Gas(3), [], []
    for s in range(2 * steps + 1):
        gas.advance(s * T_REV * TAU / steps)
        out.append((s * T_REV / steps, h(gas.v)))
        if s in (0, steps):
            hist.append(shares(gas.v))
        if s == steps:
            print("collisions per disk before the reversal:", 2 * gas.collisions / N)
            gas.v = -gas.v + error * np.random.default_rng(5).normal(size=(N, 2))
            gas.restart()
    print("error", error, "H at start, reversal, end:", out[0][1], out[steps][1], out[-1][1])
    return out, hist


exact, (first, last) = run(0.0)
rough, _ = run(1e-3)
h_eq = -1 - log(pi)                          # Maxwell distribution with <v^2> = 1
print("equilibrium H:", h_eq)

a = Plot((58, 250, 370, 24), (0, 5), (-2.4, 0.4))
a.ticks([(v, str(v)) for v in range(6)], [(y, f"{y:g}".replace("-", "−")) for y in (-2, -1.5, -1, -0.5, 0)],
        'time t / τ', 'H per disk')
a.line([(0, h_eq), (5, h_eq)], INK, "2 3", 1.2)
a.line([(T_REV, -2.4), (T_REV, 0.3)], INK, "5 2 1 2", 1)
a.line(exact, BLUE)
a.line(rough[20:], RED, "7 4")
a.text(a.px(T_REV) + 5, 38, "velocities reversed")
a.text(66, a.py(h_eq) + 15, "equilibrium value")
a.text(a.px(3.05), a.py(-1.05), "exact", color=BLUE)
a.text(a.px(2.95), a.py(h_eq) + 15, "with 0.1% errors", color=RED)

b = Plot((440, 250, 650, 24), (0, 4), (0, 1.1))
b.ticks([(v, str(v)) for v in range(5)], [(y, f"{y:g}") for y in (0, 0.25, 0.5, 0.75, 1)],
        'v² / v₀²', "share of the disks in a bin")
for i in range(14):
    x, w = b.px(i * WIDTH), b.px(WIDTH) - b.px(0)
    b.out.append(f'<rect x="{x:.1f}" y="{b.py(last[i]):.1f}" width="{w:.1f}" height="{b.y0 - b.py(last[i]):.1f}" '
                 f'fill="{GREEN}" fill-opacity="0.35" stroke="{GREEN}"/>')
b.line([(3 * WIDTH, 0), (3 * WIDTH, first[3]), (4 * WIDTH, first[3]), (4 * WIDTH, 0)], RED, "7 4")
q = exp(-WIDTH)
for i in range(14):
    b.out.append(f'<circle cx="{b.px((i + 0.5) * WIDTH):.1f}" cy="{b.py(q**i * (1 - q)):.1f}" r="3" fill="{INK}"/>')
b.text(b.px(1.3), b.py(0.9), f'{it("t")} = 0', color=RED)
b.text(b.px(1.3), b.py(0.42), f'bars: {it("t")} = 2.5 {it("τ")}', color=GREEN)
b.text(b.px(1.3), b.py(0.33), "dots: equilibrium")
save([a, b], 660, 296)
