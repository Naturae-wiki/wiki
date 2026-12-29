"""Neutral hydrogen fraction against redshift, and CMB optical depth against the redshift of a sudden reionization.

Left: neutral fractions from the Lyman-alpha forest of quasars (table 3 of Gaikwad et al. 2023,
arXiv:2304.02038, CC BY 4.0) and from stacked JWST galaxy spectra (table 3 of Umeda et al. 2025,
arXiv:2504.04683, CC BY 4.0), with a straight line from 0 at z = 5.3 to 1 at z = 10.
Right: Thomson optical depth if all gas became ionized at one redshift, and the Planck value.
Used by extragalactic-astronomy/galaxy-evolution-and-surveys/observations-of-cosmic-reionization.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, INK, RED, BLUE, GREEN, PALE

forest = [(5.0, 2.3e-5, 0, 0), (5.3, 5.1e-4, 4e-4, 8e-4), (5.5, .0072, .0035, .027), (5.6, .0163, .0083, .025), (5.7, .056, .034, .071),
          (5.8, .094, .064, .062), (5.9, .128, .074, .126), (6.0, .174, .109, .093)]
galaxies = [(5.0, 0, 0, .12), (5.8, .25, .20, .10), (7.0, .65, .35, .27), (8.6, 1, .20, 0), (10.4, 1, .40, 0)]

d = Diagram(720, 320)
m = d.axes(55, 250, 290, 195, [((z - 4.5) / 6.5, str(z)) for z in range(5, 12)],
           [(v / 1.05, s) for v, s in ((0, "0"), (.25, "0.25"), (.5, "0.5"), (.75, "0.75"), (1, "1"))],
           "redshift", "Neutral fraction of hydrogen")
p = lambda z, x: m((z - 4.5) / 6.5, x / 1.05)
d.line([p(4.5, 0), p(5.3, 0), p(10, 1), p(11, 1)], dash="6 4")
for z, x, lo, hi in galaxies:
    d.line([p(z, x - lo), p(z, x + hi)], color=RED, lw=1.8)
    a, b = p(z, x)
    d.box(a - 4.5, b - 4.5, 9, 9, fill="#ffffff", stroke=RED, lw=2)
for z, x, lo, hi in forest:
    d.line([p(z, x - lo), p(z, x + hi)], color=BLUE, lw=1.5)
    a, b = p(z, x)
    d.node(a, b, r=3.5, fill=BLUE, stroke=BLUE)
d.node(200, 205, r=3.5, fill=BLUE, stroke=BLUE)
d.text(212, 205, "quasars, forest", size=12, anchor="start")
d.box(195.5, 220.5, 9, 9, fill="#ffffff", stroke=RED, lw=2)
d.text(212, 225, "galaxies, damping wing", size=12, anchor="start")

H0 = 67.4e3 / 3.0857e22
n0 = 0.0486 * 3 * H0 ** 2 / (8 * np.pi * 6.6743e-11) / 1.6726e-27 * (0.76 + 0.06)   # electrons per m^3 today
tau = lambda z: 2 * 2.998e8 * 6.652e-29 * n0 / (3 * H0 * 0.31) * (np.sqrt(0.31 * (1 + z) ** 3 + 0.69) - 1)
m = d.axes(425, 250, 280, 195, [((z - 4) / 8, str(z)) for z in range(4, 13, 2)],
           [(v / .1, f"{v:.2f}") for v in (0, .02, .04, .06, .08, .1)],
           "redshift of a sudden reionization", "Optical depth to scattering")
q = lambda z, t: m((z - 4) / 8, t / .1)
x0, y1 = q(4, .061)
x1, y0 = q(12, .047)
d.box(x0, y1, x1 - x0, y0 - y1, fill=PALE["blue"], stroke="none")
d.line([q(z, tau(z)) for z in np.linspace(4, 12, 30)], color=RED, lw=2)
grid = np.linspace(4, 12, 4001)
for t in (.047, .061):
    z = np.interp(t, tau(grid), grid)
    print("tau", t, "-> z", round(z, 2))
    d.line([q(z, t), q(z, 0)], color=INK, dash="3 4", lw=1)
d.text(435, y1 - 12, "Planck, 0.054 ± 0.007", size=12, anchor="start")
d.shapes.append(d.lines.pop(-3))          # the curve on top of the band
d.save(__file__)
