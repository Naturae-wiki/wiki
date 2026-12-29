"""Two panels on the Sunyaev-Zeldovich effect, both computed.

(a) Change of CMB intensity against frequency for y = 8.83e-5 (thermal, non-relativistic) and for the kinetic
effect of the same gas (optical depth 0.00645) approaching at 500 km/s, multiplied by 3.
(b) Projected profiles of an isothermal beta model with core radius 0.25 Mpc: thermal effect
(1+R^2/rc^2)^(-1/2), X-ray surface brightness (1+R^2/rc^2)^(-3/2).
Used by content/extragalactic-astronomy/groups-and-clusters/sunyaev-zeldovich-effect.md.
"""
import sys
from math import exp, tanh
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE

H, KB, C, T0 = 6.626e-34, 1.381e-23, 2.998e8, 2.7255
I0 = 2 * (KB * T0) ** 3 / (H * C) ** 2 * 1e20                # MJy/sr


def planck_slope(x):
    return I0 * x**4 * exp(x) / (exp(x) - 1) ** 2


def thermal(ghz):
    x = H * ghz * 1e9 / KB / T0
    return 8.83e-5 * planck_slope(x) * (x / tanh(x / 2) - 4)


def kinetic(ghz):
    return 3 * 6.45e-3 * 5e5 / C * planck_slope(H * ghz * 1e9 / KB / T0)


d = Diagram(740, 350)
d.text(20, 18, "(a) Change of brightness, cluster centre", size=14, anchor="start", bold=True)
fy = lambda v: (v + 0.12) / 0.32
at = d.axes(65, 290, 320, 220, [(v / 700, str(v)) for v in (0, 100, 200, 300, 400, 500, 600, 700)],
            [(fy(v), s) for v, s in ((-0.1, "−0.1"), (0, "0"), (0.1, "0.1"), (0.2, "0.2"))],
            "frequency (GHz)", "change (MJy/sr)")
d.line([at(0, fy(0)), at(1, fy(0))], lw=1)
for f in (98, 150, 220):
    a = at(f / 700, fy(0))
    d.line([(a[0], a[1] - 6), (a[0], a[1] + 6)], lw=2.5)
grid = [5 + 695 * i / 70 for i in range(71)]
d.line([at(f / 700, fy(thermal(f))) for f in grid], color=RED, lw=2.4)
d.line([at(f / 700, fy(kinetic(f))) for f in grid], color=BLUE, lw=2, dash="7 4")
d.text(*at(0.72, fy(0.155)), "thermal", size=13, color=RED, anchor="start")
d.text(*at(0.03, fy(0.065)), "kinetic × 3", size=13, color=BLUE, anchor="start")
x, y = at(0.36, fy(-0.045))
d.text(x, y, "zero at 218 GHz", size=12, anchor="start")
d.line([(x + 2, y - 9), at(217.5 / 700, fy(-0.003))], lw=1)

d.text(425, 18, "(b) Profile across the cluster", size=14, anchor="start", bold=True)
q = d.axes(465, 290, 240, 220, [(v / 1.2, str(v)) for v in (0, 0.3, 0.6, 0.9, 1.2)],
           [(v / 1.05, str(v)) for v in (0, 0.5, 1)], "distance from centre (Mpc)", "signal / central signal")
rs = [1.2 * i / 40 for i in range(41)]
d.line([q(r / 1.2, (1 + (r / 0.25) ** 2) ** -0.5 / 1.05) for r in rs], color=RED, lw=2.4)
d.line([q(r / 1.2, (1 + (r / 0.25) ** 2) ** -1.5 / 1.05) for r in rs], color=OCHRE, lw=2.4, dash="8 4")
d.text(*q(0.42, 0.56), "thermal SZ", size=13, color=RED, anchor="start")
d.text(*q(0.1, 0.13), "X-rays", size=13, color=OCHRE)
d.save(__file__)
