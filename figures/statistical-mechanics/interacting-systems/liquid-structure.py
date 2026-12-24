"""Structure of a simple liquid, from a small molecular dynamics run made by this script.

500 Lennard-Jones particles, u = 4 eps [(s/r)^12 - (s/r)^6] cut at 3 s, in a periodic cube at
n s^3 = 0.844 and kT = 0.75 eps: with the argon parameters eps/k = 119.8 K, s = 0.3405 nm this is
90 K and 2.14e28 atoms per cubic metre. The starting crystal is first melted at kT = 4 eps.
Left: pair correlation function g(r), with the dilute-gas limit exp(-u/kT) at the same temperature.
Right: structure factor S(k) = <|sum_j exp(-i k.r_j)|^2> / N on the wavevectors the cube allows.
Used by content/statistical-mechanics/interacting-systems/pair-correlation-function.md.

Writes a small hand-built SVG next to this script (about one minute, fixed seed).
Run: python figures/statistical-mechanics/interacting-systems/liquid-structure.py
"""
from math import exp, pi, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
N_RED, T_RED, CUT = 0.844, 0.75, 3.0              # density, temperature and cut-off, reduced units
SIGMA = 0.3405                                    # nm
MELT, START, STEPS, DT = 500, 1300, 3500, 0.005   # steps of melting, of equilibration, in all; time step
DR = 0.025                                        # width of the distance bins

rng = np.random.default_rng(3)
N = 4 * 5 ** 3
SIDE = (N / N_RED) ** (1 / 3)
corners = np.array([(i, j, k) for i in range(5) for j in range(5) for k in range(5)])
basis = np.array([(0, 0, 0), (.5, .5, 0), (.5, 0, .5), (0, .5, .5)])
x = (corners[:, None] + basis).reshape(-1, 3) * SIDE / 5
v = rng.normal(size=(N, 3)) * 2
I, J = np.triu_indices(N, 1)


def forces(x):
    """Forces, squared distances of all pairs, total energy and total virial."""
    d = x[I] - x[J]
    d -= SIDE * np.rint(d / SIDE)
    r2 = (d * d).sum(1)
    near = r2 < CUT ** 2
    i, j, d, s6 = I[near], J[near], d[near], r2[near] ** -3
    w = 24 * (2 * s6 * s6 - s6)                   # -r du/dr
    f = (w / r2[near])[:, None] * d
    total = [np.bincount(i, f[:, c], N) - np.bincount(j, f[:, c], N) for c in range(3)]
    return np.stack(total, 1), r2, 4 * (s6 * s6 - s6).sum(), w.sum()


half = [(a, b, c) for a in range(-13, 14) for b in range(-13, 14) for c in range(14)
        if c > 0 or b > 0 or (b == 0 and a > 0)]
K = np.array(half) * 2 * pi / SIDE
K = K[(K ** 2).sum(1) < 14.5 ** 2]
edges = np.arange(0, SIDE / 2, DR)
hist, sk, energy, virial, samples, frames = 0, 0, 0, 0, 0, 0
f, *_ = forces(x)
for step in range(STEPS):
    v += DT / 2 * f
    x += DT * v
    f, r2, u, w = forces(x)
    v += DT / 2 * f
    # Andersen thermostat: a few particles per step get a fresh thermal velocity.
    hit = rng.random(N) < (0.05 if step < START else 0.01)
    v[hit] = rng.normal(size=(hit.sum(), 3)) * sqrt(4 if step < MELT else T_RED)
    if step >= START and step % 10 == 0:
        hist = hist + np.histogram(np.sqrt(r2), edges)[0]
        energy, virial, samples = energy + u / N, virial + w / N, samples + 1
        if step % 50 == 0:
            sk = sk + np.abs(np.exp(1j * x @ K.T).sum(0)) ** 2 / N
            frames += 1
r = (edges[1:] + edges[:-1]) / 2
g = hist / samples / (N / 2 * N_RED * 4 * pi / 3 * (edges[1:] ** 3 - edges[:-1] ** 3))
k = np.sqrt((K ** 2).sum(1))
bins = np.digitize(k, np.arange(0.6, 14.6, 0.2))
curve = [(k[bins == b].mean(), (sk / frames)[bins == b].mean()) for b in np.unique(bins)]

tail = 8 * pi * N_RED / 3 * (CUT ** -9 / 3 - CUT ** -3)
ptail = 16 * pi * N_RED / 3 * (2 / 3 * CUT ** -9 - CUT ** -3)
shell = (r > 1.2) & (r < 1.9)
r_min = r[shell][g[shell].argmin()]
inside = r < 1.54
k_top, s_top = max(curve, key=lambda c: c[1])
print(f"first peak g = {g.max():.2f} at {r[g.argmax()]:.3f} s; first minimum {g[shell].min():.2f} at {r_min:.2f} s")
print(f"neighbours within 1.54 s: {4 * pi * N_RED * (r ** 2 * g)[inside].sum() * DR:.2f}")
print(f"energy per particle {energy / samples + tail:.3f} eps (sum over g: "
      f"{2 * pi * N_RED * (r ** 2 * g * 4 * (r ** -12 - r ** -6))[(r > .8) & (r < CUT)].sum() * DR + tail:.3f}); "
      f"p/nkT = {1 + (virial / samples / 3 + ptail) / T_RED:.2f}")
print(f"S peak {s_top:.2f} at k s = {k_top:.2f}; S below k s = 1.6: "
      f"{(sk / frames)[k < 1.6].mean():.3f}")

W, H, Y0, Y1 = 680, 300, 252, 24
L, R, PW = 50, 402, 260


def poly(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2"{d}/>'


def text(px, py, s, color=INK, anchor="start"):
    return f'<text x="{px:.1f}" y="{py:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def xl(d):
    return L + d / 1.4 * PW          # distance in nm


def yl(q):
    return Y0 - q / 4 * (Y0 - Y1)


def xr(q):
    return R + q / 40 * PW           # wavevector in 1/nm


def yr(q):
    return Y0 - q / 3 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
path = f"M{L} {Y1}V{Y0}h{PW}M{R} {Y1}V{Y0}h{PW}"
path += "".join(f"M{xl(i / 5):.1f} {Y0}v5" for i in range(8)) + "".join(f"M{L} {yl(i):.1f}h-5" for i in range(5))
path += "".join(f"M{xr(i):.1f} {Y0}v5" for i in range(0, 41, 10)) + "".join(f"M{R} {yr(i):.1f}h-5" for i in range(4))
out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{L} {yl(1):.1f}h{PW}M{R} {yr(1):.1f}h{PW}" stroke="{INK}" stroke-dasharray="1 3"/>')
gas = [0.88 + 0.02 * i for i in range(162)]
out.append(poly([(xl(d * SIGMA), yl(exp(-4 * (d ** -12 - d ** -6) / T_RED))) for d in gas], RED, "6 4"))
out.append(poly([(xl(a * SIGMA), yl(b)) for a, b in zip(r, g) if a > 0.85], BLUE))
out.append(poly([(xr(a / SIGMA), yr(b)) for a, b in curve if a / SIGMA < 40], BLUE))
out.append(text(xl(.45), yl(3.45), "dilute gas", RED))
out.append(text(xl(.71), yl(1.4), "liquid", BLUE, "middle"))
out.append(text(xl(.47), yl(.2), "first minimum"))
out.append(f'<path d="M{xl(r_min * SIGMA):.1f} {yl(.38):.1f}V{yl(.54):.1f}" stroke="{INK}"/>')
out.append(text(L + PW, yl(.52), "no correlation: g = 1", anchor="end"))
out.append(text(xr(22), yr(2.5), "liquid", BLUE))
out.append(text(xr(0.8), yr(1) - 6, "ideal gas: S = 1"))
out.append(text(xr(2), yr(.16), "small S(0)"))
for i in range(8):
    out.append(text(xl(i / 5), Y0 + 18, f"{i / 5:g}", anchor="middle"))
for i in range(5):
    out.append(text(L - 8, yl(i) + 4, i, anchor="end"))
for i in range(0, 41, 10):
    out.append(text(xr(i), Y0 + 18, i, anchor="middle"))
for i in range(4):
    out.append(text(R - 8, yr(i) + 4, i, anchor="end"))
out.append(text(L + PW / 2, Y0 + 38, "separation r (nm)", anchor="middle"))
out.append(text(R + PW / 2, Y0 + 38, "wavevector k (1/nm)", anchor="middle"))
mid = (Y0 + Y1) / 2
out.append(f'<text transform="translate(18 {mid}) rotate(-90)" text-anchor="middle">pair correlation g(r)</text>')
out.append(f'<text transform="translate(370 {mid}) rotate(-90)" text-anchor="middle">structure factor S(k)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
