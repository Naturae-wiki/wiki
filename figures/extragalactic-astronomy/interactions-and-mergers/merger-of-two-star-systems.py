"""N-body merger of two equal spherical galaxies made of stars only (Plummer spheres, 500 particles each).

They start 8 scale radii apart on a parabolic orbit with point-mass pericentre 1 scale radius. Forces by direct
summation with softening 0.1, leapfrog steps of 0.08; units G = M = a = 1 for each galaxy.
Left: distance between the two centres against time. Right: energy per unit mass of every fifth star before and after.
The script prints the half-mass radii quoted on the page (1.29 for one galaxy, 2.26 for the bound remnant)
and the fraction of stars lost.
Used by content/extragalactic-astronomy/interactions-and-mergers/galaxy-mergers.md. Runs for about a minute.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, RED, BLUE

N, EPS, DT, STEPS = 500, 0.1, 0.08, 800
rng = np.random.default_rng(3)


def isotropic(k):
    c, p = rng.uniform(-1, 1, k), rng.uniform(0, 2 * np.pi, k)
    s = np.sqrt(1 - c * c)
    return np.c_[s * np.cos(p), s * np.sin(p), c]


def plummer():
    m = (np.arange(N) + 0.5) / N * 0.99
    r = 1 / np.sqrt(m ** (-2 / 3) - 1)
    q = []
    while len(q) < N:                       # speeds in units of the escape speed
        x, y = rng.uniform(0, 1), rng.uniform(0, 0.1)
        if y < x * x * (1 - x * x) ** 3.5:
            q.append(x)
    v = np.array(q) * np.sqrt(2) * (1 + r * r) ** -0.25
    x, v = r[:, None] * isotropic(N), v[:, None] * isotropic(N)
    return x - x.mean(0), v - v.mean(0)


def gravity(x):
    d = x[None] - x[:, None]
    w = ((d ** 2).sum(2) + EPS ** 2) ** -0.5
    return np.einsum("ijk,ij->ik", d, w ** 3) / N, -(w.sum(1) - 1 / EPS) / N


def centre(x):
    c = np.median(x, 0)
    for f in (3, 2, 1.5, 1, 1):
        near = ((x - c) ** 2).sum(1) < f * f
        c = x[near].mean(0) if near.sum() > 10 else c
    return c


def half_mass(x):
    return np.median(np.sqrt(((x - centre(x)) ** 2).sum(1)))


(x1, v1), (x2, v2) = plummer(), plummer()
D0, RP = 8.0, 1.0
v, vt = np.sqrt(4 / D0), np.sqrt(4 * RP) / D0
dx, dv = np.array([D0 / 2, 0, 0]), np.array([-np.sqrt(v * v - vt * vt) / 2, vt / 2, 0])
x, v = np.r_[x1 - dx, x2 + dx], np.r_[v1 - dv, v2 + dv]
a, phi = gravity(x)
e0 = 0.5 * (v ** 2).sum(1) + phi
tot0 = (0.5 * (v ** 2).sum() + 0.5 * phi.sum()) / N
t, sep = [], []
for k in range(STEPS):
    if k % 8 == 0:
        t.append(k * DT)
        sep.append(np.linalg.norm(centre(x[:N]) - centre(x[N:])))
    v += a * DT / 2
    x += v * DT
    a, phi = gravity(x)
    v += a * DT / 2
e1 = 0.5 * (v ** 2).sum(1) + phi
tot1 = (0.5 * (v ** 2).sum() + 0.5 * phi.sum()) / N
bound = e1 < 0
print("half-mass radius: before %.2f, bound remnant %.2f, all %.2f; lost %.1f%%; total energy %.4f -> %.4f; "
      "rms energy change %.2f, median |e0| %.2f" % (half_mass(x1), half_mass(x[bound]), half_mass(x),
      100 * (1 - bound.mean()), tot0, tot1, np.std(e1 - e0), np.median(-e0)))

d = Diagram(700, 330)
ax = d.axes(50, 270, 260, 235, [(u / 64, str(u)) for u in (0, 20, 40, 60)], [(u / 8.6, str(u)) for u in (0, 4, 8)])
d.line([ax(u / 64, w / 8.6) for u, w in zip(t, sep)], lw=1.8)
d.text(180, 308, "time")
d.text(50, 18, "distance between the centres", anchor="start")
d.line([ax(9.6 / 64, 1.7 / 8.6), ax(14 / 64, 6.4 / 8.6)], lw=0.8)
d.text(*ax(14 / 64, 6.8 / 8.6), "first passage", size=13, anchor="start")
d.text(*ax(50 / 64, 1.7 / 8.6), "merged", size=13)
E0, E1, F0, F1 = -1.4, 0.0, -1.9, 0.9
bx = d.axes(400, 270, 280, 235, [((u - E0) / (E1 - E0), f"{u:g}".replace("-", "\u2212")) for u in (-1, -0.5, 0)],
            [((u - F0) / (F1 - F0), f"{u:g}".replace("-", "\u2212")) for u in (-1.5, -1, -0.5, 0, 0.5)])


def at(u, w):
    return bx((u - E0) / (E1 - E0), (w - F0) / (F1 - F0))


d.line([at(E0, 0), at(E1, 0)], lw=0.8)
d.line([at(E0, E0), at(0, 0)], dash="5 4", lw=1.3)
for u, w in zip(e0[::5], e1[::5]):
    if not (E0 < u < E1 and F0 < w < F1):
        continue
    X, Y = at(u, w)
    if w < 0:
        d.shapes.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="2.2" fill="{BLUE}"/>')
    else:
        d.shapes.append(f'<path d="M{X:.1f} {Y - 4:.1f}l4 7h-8z" fill="{RED}"/>')
d.text(540, 308, "energy of a star before")
d.text(400, 18, "energy of the star after", anchor="start")
d.text(410, 52, "above the line: escaped", size=13, color=RED, anchor="start")
d.text(560, 248, "dashed: no change", size=13)
d.save(__file__)
