"""Pressure needed to lift the gas off a model spiral disc, against distance from its centre,
compared with the ram pressure in four surroundings. Disc: 5e10 solar masses of stars in an
exponential disc of scale length 3 kpc, with a uniform 10 solar masses of gas per square parsec
out to 15 kpc. Gas survives where the curve is above the line.
Used by content/extragalactic-astronomy/groups-and-clusters/environmental-effects-on-galaxies.md
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY

G, MSUN, PC, MP = 6.674e-11, 1.989e30, 3.086e16, 1.6726e-27
UNIT = MSUN / PC**2
S0 = 5e10 / (2 * math.pi * 3000**2)


def hold(r):
    return 2 * math.pi * G * S0 * math.exp(-r / 3) * 10 * UNIT**2


def ram(ne, v):
    return 1.15 * ne * 1e6 * MP * (v * 1e3) ** 2


d = Diagram(720, 400)
LO, HI = -14, -10
at = d.axes(80, 340, 400, 290, [(r / 15, str(r)) for r in (0, 3, 6, 9, 12, 15)],
            [((e - LO) / (HI - LO), s) for e, s in ((-14, "10⁻¹⁴"), (-13, "10⁻¹³"), (-12, "10⁻¹²"), (-11, "10⁻¹¹"), (-10, "10⁻¹⁰"))],
            "distance from the galaxy's centre (kpc)", "pressure (Pa)")
Y = lambda p: (math.log10(p) - LO) / (HI - LO)
d.line([at(r / 15, Y(hold(r))) for r in (0, 15)], color=BLUE, lw=3)
d.text(*at(0.17, 0.80), "held by the disc's gravity", color=BLUE, anchor="start")
for name, ne, v in (("cluster core", 1e-2, 2000), ("inner cluster", 1e-3, 1500),
                    ("cluster outskirts", 1e-4, 1000), ("galaxy group", 1e-4, 500)):
    y = Y(ram(ne, v))
    d.line([at(0, y), at(1, y)], color=RED, dash="7 4")
    px, py = at(1, y)
    d.text(px + 10, py - 8, name, color=RED, anchor="start")
    d.text(px + 10, py + 9, f"{ne * 1e6:.0f} electrons/m³, {v} km/s", size=12, anchor="start")
    r = 3 * math.log(hold(0) / ram(ne, v))
    if 0 < r < 15:
        x, yy = at(r / 15, y)
        d.node(x, yy, r=5, fill=INK)
        d.line([(x, yy), at(r / 15, 0)], color=GREY, dash="2 3")
        d.text(x - 8, at(0, 0.06)[1], f"{r:.1f} kpc", size=13, anchor="end")
d.save(__file__)
