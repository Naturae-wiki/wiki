"""Restricted three-body model of a prograde, coplanar, parabolic encounter between two equal
point masses, in the spirit of Toomre and Toomre (1972). Massless test stars start on circular
orbits at 0.2 to 0.6 of the pericentre distance around one mass; the panels show them before
pericentre, at pericentre, and later, when a bridge and a tail have formed. Each panel is centred on the
stars' own galaxy (black dot); the square is the companion. Units: G = M = q = 1.
Used by extragalactic-astronomy/interactions-and-mergers/galaxy-interactions-and-tidal-tails."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, INK, RED, BLUE

rng = np.random.default_rng(1)
R = np.repeat([0.2, 0.3, 0.4, 0.5, 0.6], [12, 18, 26, 40, 56]); th = rng.uniform(0, 2 * np.pi, R.size)
s = np.c_[R * np.cos(th), R * np.sin(th)]; u = np.sqrt(1 / R)[:, None] * np.c_[-np.sin(th), np.cos(th)]
# relative orbit of the two masses: parabola with pericentre 1, total mass 2, started at t = -T
def body(t):  # Barker's equation solved numerically for the parabolic two-body orbit
    D = np.cbrt(3 * t * np.sqrt(2 / 8) + np.sqrt((3 * t * np.sqrt(2 / 8)) ** 2 + 1)) ; D = D - 1 / D
    x, y = 1 - D**2, 2 * D  # relative position of the companion, pericentre at (1, 0)
    return np.array([x, y])
dt, t, snaps, out = 0.002, -6.0, [-2.0, 0.0, 4.0], []
def acc(p, t):
    r = body(t); h, c = -0.5 * r, 0.5 * r  # equal masses about the centre of mass
    a = 0
    for q in (h, c):
        d = p - q; a = a - d / ((d**2).sum(1) ** 1.5 + 1e-4)[:, None]
    return a
s = s + (-0.5 * body(t)); u = u + (-0.5 * (body(t + 1e-4) - body(t)) / 1e-4)
while snaps:
    u += 0.5 * dt * acc(s, t); s += dt * u; t += dt; u += 0.5 * dt * acc(s, t)
    if t >= snaps[0] - 1e-9:
        out.append((t, s.copy(), body(t))); snaps.pop(0)
d = Diagram(720, 290)
for k, ((tt, p, r), lab) in enumerate(zip(out, ["before pericentre", "at pericentre", "later"])):
    cx, cy, sc = 120 + 240 * k, 150, 36          # 36 px per pericentre distance
    d.text(cx, 18, lab, size=14)
    p = p + 0.5 * r                              # frame centred on the stars' own galaxy
    for x, y in p:
        if abs(x) < 3.2 and abs(y) < 3.4:
            d.node(cx + sc * x, cy - sc * y, r=2, fill=BLUE, stroke=BLUE, lw=0)
    hx, hy = 0.0, 0.0; d.node(cx + sc * hx, cy - sc * hy, r=6, fill=INK, stroke=INK)
    qx, qy = r
    if abs(qx) < 3.2 and abs(qy) < 3.4:
        d.box(cx + sc * qx - 6, cy - sc * qy - 6, 12, 12, fill=RED, stroke=RED)
    else:
        d.text(cx + 105, 270, "companion: off panel, lower right", size=12, color=RED, anchor="end")
d.save(__file__)
