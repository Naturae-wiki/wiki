"""Structure of a standard solar model: temperature, density, enclosed mass and luminosity against
radius (left), and the hydrogen mass fraction at the start and today (right).
Values read from Model S of J. Christensen-Dalsgaard (files published with "Solar structure and
evolution", Living Reviews in Solar Physics 18, 2, 2021, CC BY 4.0).
Used by content/solar-physics/solar-interior/standard-solar-model.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

X = [0, .02, .04, .06, .08, .1, .12, .14, .16, .18, .2, .22, .25, .28, .32, .36, .4, .45, .5, .55, .6, .65, .69,
     .71, .72, .75, .8, .85, .9, .95, 1]
T = [15.7, 15.5, 15.1, 14.6, 13.9, 13.1, 12.3, 11.5, 10.8, 10.0, 9.38, 8.77, 7.95, 7.22, 6.40, 5.71, 5.12, 4.50,
     3.98, 3.53, 3.13, 2.75, 2.42, 2.23, 2.12, 1.82, 1.37, .961, .599, .274, .006]
RHO = [154, 149, 137, 120, 103, 87.4, 73.5, 61.5, 51.2, 42.4, 34.9, 28.6, 20.9, 15.1, 9.63, 6.14, 3.93, 2.28, 1.35,
       .819, .507, .321, .227, .192, .179, .142, .0916, .0538, .0262, .00791, 0]
Q = [0, .001, .007, .02, .044, .076, .118, .166, .22, .277, .336, .396, .482, .561, .654, .729, .79, .848, .89, .921,
     .944, .96, .971, .975, .977, .983, .99, .995, .998, 1, 1]
L = [0, .007, .053, .152, .293, .451, .602, .729, .826, .894, .938, .966, .988, .997, .999] + [1] * 16
H = [.338, .35, .385, .434, .488, .54, .585, .622, .65, .67, .684, .693, .702, .706, .71, .712, .713, .715, .716, .717,
     .718, .719, .728, .736, .737, .737, .737, .737, .737, .737, .737]

d = Diagram(760, 372)
W, HH, Y0 = 290, 270, 318
ticks = [(v / 5, f"{v / 5:g}") for v in range(6)]
a = d.axes(60, Y0, W, HH, ticks, ticks, "radius / R", "fraction of maximum", 13)
b = d.axes(445, Y0, W, HH, ticks, [(v / 8, f"{v / 10:g}") for v in range(0, 9, 2)], "radius / R",
           "hydrogen mass fraction", 13)
for f in (a, b):                       # base of the convection zone
    d.line([f(.712, 0), f(.712, 1)], GREY, 1, dash="2 4")
for ys, m, c, dash in ((T, 15.7, RED, "9 4"), (RHO, 154, BLUE, "2 3"), (Q, 1, INK, None), (L, 1, OCHRE, "10 3 2 3")):
    d.line([a(x, y / m) for x, y in zip(X, ys)], c, 2, dash=dash)
d.line([b(0, .709 / .8), b(1, .709 / .8)], BLUE, 1.8, dash="7 4")
d.line([b(x, y / .8) for x, y in zip(X, H)], INK, 2.2)
t = lambda f, u, v, s, c=INK, an="start": d.text(*f(u, v), s, 13, c, an)
t(a, .27, .935, "luminosity", OCHRE)
t(a, .42, .74, "mass")
t(a, .43, .36, "temperature", RED)
t(a, .3, .125, "density", BLUE)
t(b, .03, .95, "at the start", BLUE)
t(b, .16, .68, "today")
t(b, .74, .55, "convection")
t(b, .74, .49, "zone")
d.save(__file__)
