"""Left: line-of-sight velocity against projected distance for a mock cluster with the mass profile
measured for Coma (NFW, M200 = 1.04e15 Msun, r200 = 2.07 Mpc, rs = 0.73 Mpc; Pedratti et al. 2026):
galaxies drawn from an isotropic Jeans model, a uniform background, and the escape speed at that
distance. Right: measured shares of galaxies by colour and of mass in Coma.
Used by extragalactic-astronomy/groups-and-clusters/galaxy-clusters."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

G, M200, R200, RS = 4.30091e-9, 1.04e15, 2.07, 0.73      # Mpc, km/s, solar masses
mu = lambda x: np.log(1 + x) - x / (1 + x)
mass = lambda r: M200 * mu(r / RS) / mu(R200 / RS)
vesc = lambda r: np.sqrt(2 * G * M200 / mu(R200 / RS) * np.log(1 + r / RS) / r)
rho = lambda r: 1 / (r / RS * (1 + r / RS) ** 2)
grid = np.geomspace(0.01, 60, 3000)
f = rho(grid) * G * mass(grid) / grid ** 2
tail = np.concatenate([np.cumsum((0.5 * (f[1:] + f[:-1]) * np.diff(grid))[::-1])[::-1], [0]])
sig = np.sqrt(tail / rho(grid))                             # isotropic Jeans equation

def mock(n, rmax, rng):
    r = np.interp(rng.random(n) * mu(rmax / RS), mu(grid / RS), grid)
    c = rng.uniform(-1, 1, n)
    v = rng.normal(0, np.interp(r, grid, sig)[:, None], (n, 3))
    ok = (v ** 2).sum(1) < vesc(r) ** 2
    return (r * np.sqrt(1 - c * c))[ok], v[ok, 0]

R, v = mock(200000, 10.0, np.random.default_rng(0))
s = R < R200
print("dispersion inside r200: %.0f km/s; V200/sqrt2: %.0f; escape at r200: %.0f" % (
    v[s].std(), np.sqrt(G * M200 / R200 / 2), vesc(R200)))

d = Diagram(800, 440)
d.text(230, 16, "(a) velocity and distance (mock cluster)", bold=True)
d.text(630, 16, "(b) what Coma contains", bold=True)
px, py = (lambda x: 70 + x / 3 * 330), (lambda u: 230 - u / 5000 * 165)
d.axes(70, 395, 330, 330, [(x / 3, x) for x in (0, 1, 2, 3)], [((u + 5000) / 10000, u) for u in (-4000, -2000, 0, 2000, 4000)],
       "projected distance from the centre (Mpc)", "velocity relative to the mean (km/s)")
rng = np.random.default_rng(4)
R, v = mock(420, 5.0, rng)
s = R < 2.95
for a, b in zip(R[s], v[s]):
    d.node(px(a), py(b), r=2, fill=BLUE, stroke=BLUE, lw=0)
bx, bv = 3 * np.sqrt(rng.random(75)), rng.uniform(-4900, 4900, 75)
for a, b in zip(bx, bv):
    if abs(b) > vesc(a) * 1.05 and a < 2.93:
        d.line([(px(a) - 3, py(b) - 3), (px(a) + 3, py(b) + 3)], color=GREY, lw=1.2)
        d.line([(px(a) - 3, py(b) + 3), (px(a) + 3, py(b) - 3)], color=GREY, lw=1.2)
rr = np.linspace(0.05, 3, 30)
for q in (1, -1):
    d.line([(px(a), py(q * vesc(a))) for a in rr], color=RED, lw=2)

def bar(y, title, parts):
    d.text(480, y - 14, title, size=13, anchor="start")
    x = 480
    for lab, frac, fill in parts:
        d.box(x, y, frac * 290, 40, "%d%%" % round(100 * frac), fill=fill, size=13)
        x += frac * 290
bar(100, "galaxies by colour (1632 members)", [("", .7451, PALE["red"]), ("", .102, PALE["green"]), ("", .153, PALE["blue"])])
d.text(588, 156, "red sequence", size=13)
d.line([(711, 142), (700, 170)], lw=0.8); d.text(695, 180, "between", size=13)
d.text(748, 156, "blue", size=13)
bar(270, "mass inside 2.07 Mpc", [("", .85, PALE["grey"]), ("", .15, PALE["ochre"])])
d.text(603, 326, "dark matter", size=13)
d.text(748, 326, "gas and stars", size=13)
d.save(__file__)
