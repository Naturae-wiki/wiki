"""Two-dimensional toy cosmic web: a smooth random displacement field moves an even grid of points
(Zel'dovich approximation), next to points scattered at random, with the pair statistics of both.

Used by content/extragalactic-astronomy/galaxy-evolution-and-surveys/cosmic-web-as-observed.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, INK, RED, BLUE, GREY

rng = np.random.default_rng(11)
BOX, NG, NGAL = 200.0, 256, 1500                      # box side in Mpc, grid cells, points kept
k1 = 2 * np.pi * np.fft.fftfreq(NG, BOX / NG)
kx, ky = np.meshgrid(k1, k1, indexing="ij")
k = np.hypot(kx, ky)
k[0, 0] = 1
white = np.fft.fft2(rng.normal(size=(NG, NG)))
delta = white * k**-0.6 * np.exp(-(k * 3.0)**2 / 2)   # red spectrum, smoothed on 3 Mpc
delta[0, 0] = 0
delta *= 1.0 / np.fft.ifft2(delta).real.std()         # linear contrast of rms 1
q = (np.arange(NG) + 0.5) * BOX / NG
qx, qy = np.meshgrid(q, q, indexing="ij")
x = (qx + np.fft.ifft2(1j * kx / k**2 * delta).real) % BOX
y = (qy + np.fft.ifft2(1j * ky / k**2 * delta).real) % BOX
pick = rng.choice(NG * NG, NGAL, replace=False)
web = np.c_[x.ravel()[pick], y.ravel()[pick]]
rnd = rng.uniform(0, BOX, (NGAL, 2))

edges = np.arange(2, 42.1, 4)


def xi(p):
    d = np.abs(p[:, None] - p[None])
    d = np.minimum(d, BOX - d)
    r = np.hypot(d[..., 0], d[..., 1])[np.triu_indices(len(p), 1)]
    dd = np.histogram(r, edges)[0]
    rr = np.pi * np.diff(edges**2) / BOX**2 * len(p) * (len(p) - 1) / 2
    return dd / rr - 1


d = Diagram(820, 330)
W = 240


def panel(x0, y0, p, title):
    d.box(x0, y0, W, W, lw=1)
    d.text(x0 + W / 2, y0 - 16, title, size=14)
    s = 3 + (W - 6) * p / BOX
    path = "".join(f"M{x0 + a:.0f} {y0 + b:.0f}h0" for a, b in s)
    d.shapes.append(f'<path d="{path}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" fill="none"/>')


panel(12, 40, web, "(a) displaced by gravity")
panel(272, 40, rnd, "(b) scattered at random")
d.line([(12, 296), (12 + W / 4, 296)], lw=2)
d.text(12 + W / 4 + 8, 296, "50 Mpc", size=13, anchor="start")

mid = (edges[1:] + edges[:-1]) / 2
a, b = xi(web), xi(rnd)
top = 1.6
f = d.axes(572, 280, 230, 224, [(t / 40, str(t)) for t in (0, 10, 20, 30, 40)],
           [((v + 0.2) / (top + 0.2), f"{v:g}") for v in (0, 0.5, 1, 1.5)],
           "separation (Mpc)", "(c) excess of pairs, ξ", size=12)
pt = lambda r, v: f(r / 40, (v + 0.2) / (top + 0.2))
d.line([pt(0, 0), pt(40, 0)], color=GREY, lw=1)
for v, c, dash in ((a, RED, None), (b, BLUE, "5 4")):
    d.line([pt(r, w) for r, w in zip(mid, v)], color=c, lw=2, dash=dash)
print(np.round(a, 2), np.round(b, 3))
d.text(*pt(8.5, 0.62), "web (a)", color=RED, size=13, anchor="start")
d.text(*pt(20, -0.1), "random (b)", color=BLUE, size=13, anchor="start")
d.save(__file__)
