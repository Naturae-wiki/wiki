"""Green-Kubo integrals for a model of liquid argon.

Molecular dynamics of 108 atoms with the Lennard-Jones force (epsilon/k = 119.8 K, sigma = 0.3405 nm)
in a periodic cube at density 0.70 per sigma^3, near 120 K, without any imposed flow. Left: normalized
autocorrelation of the velocity and of the shear stress. Right: viscosity as a function of the upper
limit of the time integral. Takes under a minute.
Used by content/statistical-mechanics/stochastic-and-nonequilibrium-processes/green-kubo-relations.md.

Run: python figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/liquid-argon-green-kubo.py
"""
from math import sqrt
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


N, RHO, DT, STEPS, EVERY = 108, 0.70, 0.005, 90_000, 4
EPS, SIG, M = 119.8 * 1.380649e-23, 0.3405e-9, 39.948 * 1.66053907e-27
T_PS = 1e12 * SIG * sqrt(M / EPS)                  # reduced time unit in ps
ETA_UNIT = 1e3 * sqrt(M * EPS) / SIG**2            # reduced viscosity unit in mPa s
L = (N / RHO) ** (1 / 3)
I, J = np.triu_indices(N, 1)


def forces(x):
    """Forces and the pair part of six stress components, times volume (reduced units)."""
    d = x[:, I] - x[:, J]
    d -= L * np.rint(d / L)
    r2 = (d * d).sum(0)
    k = np.flatnonzero(r2 < 6.25)
    d, i6 = d[:, k], r2[k] ** -3
    fd = 24 * i6 * (2 * i6 - 1) / r2[k] * d
    f = np.array([np.bincount(I[k], c, N) - np.bincount(J[k], c, N) for c in fd])
    return f, fd @ d.T


def run(seed=5):
    """Velocity-Verlet run; returns temperature, velocities and stress samples."""
    rng = np.random.default_rng(seed)
    cell = np.array([(0, 0, 0), (.5, .5, 0), (.5, 0, .5), (0, .5, .5)])
    grid = np.array([(i, j, k) for i in range(3) for j in range(3) for k in range(3)])
    x = ((grid[:, None] + cell).reshape(-1, 3) * L / 3).T
    v = rng.normal(size=(3, N))
    v -= v.mean(1, keepdims=True)
    f, _ = forces(x)
    vs, ps, ts = [], [], []
    for t in range(-6000, STEPS):
        v += DT / 2 * f
        x = x + DT * v
        f, s = forces(x)
        v += DT / 2 * f
        if t < -1000 and t % 20 == 0:                # equilibrate at 119.8 K, then constant energy
            v *= sqrt(3 * (N - 1) / (v * v).sum())
        if t >= 0 and t % EVERY == 0:
            p = s + v @ v.T
            ps.append((p[0, 1], p[1, 2], p[2, 0], (p[0, 0] - p[1, 1]) / 2, (p[1, 1] - p[2, 2]) / 2))
            vs.append(v.ravel().copy())
            ts.append((v * v).sum() / (3 * N - 3))
    return np.mean(ts), np.array(vs), np.array(ps)


def correlate(a, lags):
    """Autocorrelation along axis 0, averaged over the columns."""
    n, out = len(a), np.zeros(lags)
    for col in a.T:
        z = np.abs(np.fft.rfft(col, 2 * n)) ** 2
        out += np.fft.irfft(z)[:lags] / np.arange(n, n - lags, -1)
    return out / a.shape[1]


temp, vs, ps = run()
step = DT * EVERY
lags = round(4.0 / T_PS / step) + 1
cv, cp = correlate(vs, lags), correlate(ps, lags)
time = np.arange(lags) * step * T_PS


def running(c):
    return np.concatenate([[0], np.cumsum((c[1:] + c[:-1]) / 2)]) * step


eta = running(cp) / (temp * L**3) * ETA_UNIT
diff = running(cv) * SIG**2 / (T_PS * 1e-12)
i2 = round(2 / time[1])
print(f"T = {temp * 119.8:.1f} K, eta(2 ps) = {eta[i2]:.4f} mPa s, D(2 ps) = {diff[i2]:.3g} m2/s")

a = Plot((56, 250, 310, 24), (0, 1.5), (-0.1, 1))
a.ticks([(t, f"{t:g}") for t in (0, 0.5, 1, 1.5)], [(y, f"{y:g}") for y in (0, 0.5, 1)],
        "time t (ps)", "normalized correlation")
a.out.append(f'<path d="M56 {a.py(0):.1f}H310" stroke="{INK}" stroke-width="0.7"/>')
keep = time <= 1.5
a.line(list(zip(time[keep], cv[keep] / cv[0])), BLUE)
a.line(list(zip(time[keep], cp[keep] / cp[0])), RED, "7 4")
a.key(170, 44, "velocity", BLUE)
a.key(170, 66, "shear stress", RED, "7 4")

REF = 0.1139                                       # measured value at 124 K and this density (CoolProp)
b = Plot((400, 250, 640, 24), (0, 4), (0, 0.15))
b.ticks([(t, str(t)) for t in range(5)], [(y, f"{y:g}") for y in (0, 0.05, 0.1, 0.15)],
        "upper limit of the integral (ps)", "viscosity (mPa s)")
b.line([(0, REF), (4, REF)], INK, "2 4")
b.line(list(zip(time[::2], eta[::2])), RED)
b.text(b.px(4), b.py(REF) - 16, "measured, argon", "end")
b.text(b.px(1.0), b.py(0.07), "Green-Kubo integral", color=RED)
save([a, b], 660, 296)
