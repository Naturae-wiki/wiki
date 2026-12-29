"""Measured mean Lyman-alpha transmission and temperature of the intergalactic gas against redshift.

Data: tables 1 and 2 of Gaikwad et al. (2021), arXiv:2009.00016, CC BY 4.0. The dashed curve is the
transmission of uniform gas with constant ionization rate and temperature, matched at z = 2.
Used by extragalactic-astronomy/galaxy-evolution-and-surveys/lyman-alpha-forest-and-intergalactic-medium.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, RED, BLUE

z = np.arange(2.0, 3.9, 0.2)
F = [.8690, .8261, .7919, .7665, .7398, .7105, .6731, .5927, .5320, .4695]
dF = [.0214, .0206, .0210, .0216, .0212, .0213, .0223, .0247, .0280, .0278]
T = [9500, 11000, 12750, 13500, 14750, 14750, 12750, 11250, 10250, 9250]
dT = [1393, 1028, 1132, 1390, 1341, 1322, 1493, 1125, 1070, 876]

d = Diagram(720, 300)
xt = [((a - 1.8) / 2.2, f"{a:.1f}") for a in (2, 2.5, 3, 3.5, 4)]


def panel(x, lo, hi, ticks, labels, title, y, dy, color, square):
    m = d.axes(x, 240, 275, 185, xt, [((t - lo) / (hi - lo), s) for t, s in zip(ticks, labels)], "redshift", title)
    p = lambda a, b: m((a - 1.8) / 2.2, (b - lo) / (hi - lo))
    for a, b, e in zip(z, y, dy):
        d.line([p(a, b - e), p(a, b + e)], color=color, lw=1.8)
        px, py = p(a, b)
        if square:
            d.box(px - 4, py - 4, 8, 8, fill=color, stroke=color)
        else:
            d.node(px, py, r=4.5, fill=color, stroke=color)
    return p


p = panel(65, 0.2, 1, [.2, .4, .6, .8, 1], ["0.2", "0.4", "0.6", "0.8", "1"], "Mean transmission", F, dF, BLUE, False)
H = lambda a: np.sqrt(0.31 * (1 + a) ** 3 + 0.69)
tau = lambda a: -np.log(F[0]) * ((1 + a) / 3) ** 6 * H(2) / H(a)
print("uniform model at 3.0, 3.8:", np.exp(-tau(3.0)), np.exp(-tau(3.8)))
d.line([p(a, np.exp(-tau(a))) for a in np.linspace(2, 3.9, 30)], color=RED, dash="6 4")
d.text(75, 215, "dashed: uniform gas,", size=12, anchor="start")
d.text(75, 230, "constant ionization rate", size=12, anchor="start")
panel(425, 6000, 18000, [6000, 10000, 14000, 18000], ["6000", "10000", "14000", "18000"],
      "Temperature at mean density (K)", T, dT, RED, True)
d.save(__file__)
