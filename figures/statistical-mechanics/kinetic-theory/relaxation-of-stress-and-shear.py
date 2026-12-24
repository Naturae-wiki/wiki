"""Fast relaxation of a velocity distribution and slow relaxation of a flow.

Left: Monte Carlo (hard spheres, uniform gas) decay of the kinetic anisotropy of two crossing
argon beams, 100 K and +-300 m/s, against the exponential with the stress relaxation time
1.27 tau. Right: decay rate of a sinusoidal shear flow of wavenumber k in the BGK model, from its
exact dispersion relation, with the hydrodynamic law nu k^2.
Used by content/statistical-mechanics/kinetic-theory/relaxation-time.md.

Run: python figures/statistical-mechanics/kinetic-theory/relaxation-of-stress-and-shear.py
"""
from math import erfc, exp, log10, pi, sqrt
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



def anisotropy(t_max=5, n=1_000_000, dt=0.0125, seed=2):
    """<vx^2> - <vy^2 + vz^2>/2 relative to its start; time in final mean free times."""
    rng = np.random.default_rng(seed)
    kb, m, u = 1.380649e-23, 39.948 * 1.66053907e-27, 300.0
    v = rng.normal(size=(n, 3)) * sqrt(kb * 100 / m)
    v[: n // 2, 0] += u
    v[n // 2 :, 0] -= u
    v_mean = sqrt(8 * kb * (100 + m * u * u / (3 * kb)) / (pi * m))
    result = []
    for step in range(round(t_max / dt) + 1):
        if step % round(0.5 / dt) == 0:
            s = (v**2).mean(0)
            result.append((step * dt, s[0] - (s[1] + s[2]) / 2))
        order = rng.permutation(n)
        a, b = order[: n // 2], order[n // 2 :]
        g = np.linalg.norm(v[a] - v[b], axis=1)
        hit = rng.random(n // 2) < g * dt / (sqrt(2) * v_mean)
        a, b, g = a[hit], b[hit], g[hit]
        z, phi = rng.uniform(-1, 1, a.size), rng.uniform(0, 2 * pi, a.size)
        r = np.sqrt(1 - z * z)
        half = np.stack([z, r * np.cos(phi), r * np.sin(phi)], 1) * g[:, None] / 2
        centre = (v[a] + v[b]) / 2
        v[a], v[b] = centre + half, centre - half
    return [(t, s / result[0][1]) for t, s in result]


def rate(q):
    """Decay rate times tau_R of a BGK shear wave with q = k v_th tau_R < sqrt(pi/2)."""
    lo, hi = 1e-12, 1.0                         # bisection for a = 1 - rate
    for _ in range(60):
        a = (lo + hi) / 2
        excess = sqrt(pi / 2) / q * exp(a * a / (2 * q * q)) * erfc(a / (sqrt(2) * q)) - 1
        lo, hi = (a, hi) if excess > 0 else (lo, a)
    return 1 - a


a = Plot((56, 250, 310, 24), (0, 5.2), (-2, 0.1))
a.ticks([(t, str(t)) for t in range(6)], [(0, "1"), (-1, "0.1"), (-2, "0.01")],
        'time t / τ', "remaining anisotropy")
a.line([(0, 0), (5.08, -5.08 / 1.27 * log10(2.718281828))], INK)
for t, s in anisotropy():
    print(t, round(s, 4))
    a.out.append(f'<circle cx="{a.px(t):.1f}" cy="{a.py(log10(s)):.1f}" r="4" fill="white" stroke="{RED}" stroke-width="2"/>')
a.out.append(f'<circle cx="173" cy="36" r="4" fill="white" stroke="{RED}" stroke-width="2"/>')
a.text(192, 40, "simulated beams", color=RED)
a.key(160, 58, f'exp(−{it("t")}/1.27{it("τ")})', INK)

b = Plot((400, 250, 650, 24), (0, 1.5), (0, 1.25))
b.ticks([(x, f"{x:g}") for x in (0, 0.5, 1, 1.5)], [(y, f"{y:g}") for y in (0, 0.5, 1)],
        'scaled wavenumber q',
        'decay rate × relaxation time')
b.line([(i / 50, (i / 50) ** 2) for i in range(56)], INK, "6 4")
b.line([(0, 1), (1.5, 1)], BLUE, "2 3")
b.line([(0, 0)] + [(q, rate(q)) for q in [i / 40 for i in range(2, 51)] + [1.2533]], RED)
b.key(412, 88, "BGK, exact", RED)
b.key(412, 108, 'diffusive, νk²', INK, "6 4")
b.key(412, 42, "uniform disturbance", BLUE, "2 3")
save([a, b], 660, 296)
