"""Energy generation in the solar core: power released per kilogram (left) and power released per unit
of radius together with the luminosity reached (right), against radius.
Values read from Model S of J. Christensen-Dalsgaard (files published with "Solar structure and
evolution", Living Reviews in Solar Physics 18, 2, 2021, CC BY 4.0).
Used by content/solar-physics/solar-interior/solar-core-and-energy-generation.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY

X = [i / 100 for i in range(41)]
# power per kilogram in mW/kg, dL/dr in units of L/R, enclosed luminosity in units of L
EPS = [1.71, 1.69, 1.65, 1.59, 1.5, 1.41, 1.29, 1.18, 1.06, 0.937, 0.82, 0.708, 0.604, 0.508, 0.423, 0.347,
     0.283, 0.228, 0.182, 0.144, 0.113, 0.0887, 0.0692, 0.0539, 0.0419, 0.0326, 0.0252, 0.0184, 0.0121, 0.00752,
     0.00487, 0.0034, 0.00249, 0.00187, 0.00142, 0.00108, 0.000825, 0.00063, 0.000482, 0.000368, 0.000282]
DL = [5.97e-117, 0.285, 1.09, 2.26, 3.62, 4.98, 6.17, 7.09, 7.69, 7.95, 7.9, 7.57, 7.04, 6.37, 5.61, 4.84, 4.08,
     3.38, 2.75, 2.21, 1.74, 1.36, 1.05, 0.809, 0.617, 0.469, 0.352, 0.249, 0.158, 0.0939, 0.0582, 0.0387,
     0.0271, 0.0193, 0.0139, 0.01, 0.00723, 0.00521, 0.00376, 0.00271, 0.00195]
L = [0, 0.000955, 0.00743, 0.0239, 0.0533, 0.0964, 0.152, 0.219, 0.293, 0.372, 0.451, 0.529, 0.602, 0.669,
     0.729, 0.782, 0.826, 0.863, 0.894, 0.919, 0.938, 0.954, 0.966, 0.975, 0.982, 0.988, 0.992, 0.995, 0.997,
     0.998, 0.999, 0.999, 0.999, 1, 1, 1, 1, 1, 1, 1, 1]

d = Diagram(760, 372)
W, HH, Y0 = 290, 270, 318
ticks = [(v / 4, f"{v / 10:g}") for v in range(5)]
a = d.axes(60, Y0, W, HH, ticks, [(v / 4, f"{v / 2:g}") for v in range(5)], "radius / R",
           "power per kilogram (mW/kg)", 13)
b = d.axes(445, Y0, W, HH, ticks, [(v / 5, f"{v / 5:g}") for v in range(6)], "radius / R",
           "fraction of maximum", 13)
d.line([a(x / .4, y / 2) for x, y in zip(X, EPS)], RED, 2.2)
d.line([b(x / .4, y / 7.97) for x, y in zip(X, DL)], RED, 2.2, dash="8 4")
d.line([b(x / .4, y) for x, y in zip(X, L)], INK, 2.2)
for x in (.106, .256):
    d.line([b(x / .4, 0), b(x / .4, 1)], GREY, 1, dash="2 4")
d.text(*a(.33, .5), "highest at the centre", 13, RED, "start")
d.text(*b(.68, .9), "luminosity", 13, INK, "start")
d.text(*b(.665, .47), "power", 13, RED, "start")
d.text(*b(.665, .41), "per unit", 13, RED, "start")
d.text(*b(.665, .35), "radius", 13, RED, "start")
d.text(*b(.275, .12), "50%", 13, GREY, "start")
d.text(*b(.65, .12), "99%", 13, GREY, "start")
d.save(__file__)
