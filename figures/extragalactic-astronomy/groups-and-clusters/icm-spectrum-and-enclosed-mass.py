"""Two panels on the intracluster medium, both computed.

(a) Bremsstrahlung continuum per unit photon energy, T^(-1/2) exp(-E/kT), for 3.5, 7 and 14 keV at equal
density and constant Gaunt factor, relative to the low-energy level at 7 keV.
(b) Hydrostatic total mass and gas mass inside radius r for an isothermal beta model (kT = 7 keV,
n0 = 4000 per cubic metre, core radius 0.25 Mpc).
Used by content/extragalactic-astronomy/groups-and-clusters/intracluster-medium.md.
"""
import sys
from math import atan, exp, log10, pi, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN

G, MP, KEV, MPC, MSUN = 6.674e-11, 1.6726e-27, 1.602e-16, 3.086e22, 1.989e30
RC = 0.25


def total(r):
    x = r / RC
    return 2 * 7 * KEV * r * MPC / (G * 0.6 * MP) * x * x / (1 + x * x) / MSUN


def gas(r):
    x = r / RC
    return 4 * pi * 1.14 * MP * 4e3 * (RC * MPC) ** 3 * (x - atan(x)) / MSUN


d = Diagram(720, 350)


def panel(x0, w, xr, yr, xt, yt, xl, yl):
    lx, ly = [log10(v) for v in xr], [log10(v) for v in yr]
    fx = lambda v: (log10(v) - lx[0]) / (lx[1] - lx[0])
    fy = lambda v: (log10(v) - ly[0]) / (ly[1] - ly[0])
    at = d.axes(x0, 290, w, 220, [(fx(v), s) for v, s in xt], [(fy(v), s) for v, s in yt], xl, yl)
    return lambda x, y: at(fx(x), fy(y))


d.text(20, 18, "(a) Spectrum gives the temperature", size=14, anchor="start", bold=True)
p = panel(60, 270, (0.5, 60), (0.01, 2), [(v, str(v)) for v in (0.5, 1, 3, 10, 30)],
          [(0.01, "0.01"), (0.1, "0.1"), (1, "1")], "photon energy (keV)", "relative brightness per keV")
for kt, col, dash, lab in ((3.5, BLUE, "2 4", 200), (7, INK, None, 222), (14, RED, "8 4", 244)):
    pts = []
    for i in range(61):
        e = 0.5 * 120 ** (i / 60)
        y = sqrt(7 / kt) * exp(-e / kt)
        if y >= 0.01:
            pts.append(p(e, y))
    d.line(pts, color=col, lw=2.2, dash=dash)
    d.line([(78, lab), (112, lab)], color=col, lw=2.2, dash=dash)
    d.text(120, lab, f"{kt} keV", size=13, color=col, anchor="start")

d.text(385, 18, "(b) Hydrostatic mass and gas mass", size=14, anchor="start", bold=True)
q = panel(430, 250, (0.1, 2), (1e11, 2e15), [(v, str(v)) for v in (0.1, 0.25, 0.5, 1, 2)],
          [(1e11, "10¹¹"), (1e12, "10¹²"), (1e13, "10¹³"), (1e14, "10¹⁴"), (1e15, "10¹⁵")],
          "radius r (Mpc)", "mass inside r (solar masses)")
rs = [0.1 * 20 ** (i / 40) for i in range(41)]
d.line([q(r, total(r)) for r in rs], color=INK, lw=2.2)
d.line([q(r, gas(r)) for r in rs], color=BLUE, lw=2.2, dash="7 4")
d.text(*q(0.16, 1.4e14), "total", size=13)
d.text(*q(0.17, 3.2e11), "gas", size=13, color=BLUE)
for r in (0.25, 0.5, 1.3):
    a, b = q(r, total(r)), q(r, gas(r))
    d.line([a, b], color=GREEN, lw=1.2, dash="2 3")
    d.text(b[0] + 4, b[1] + 18, f"{100 * gas(r) / total(r):.0f}%", size=13, color=GREEN, anchor="start")
d.save(__file__)
