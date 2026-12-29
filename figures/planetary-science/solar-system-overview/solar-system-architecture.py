"""The solar system on a logarithmic distance scale: the eight planets at their semi-major axes,
each drawn with a circle whose area grows with diameter, labelled with mean density, plus the
asteroid belt, the Kuiper belt and the Oort cloud (schematic, around the 50 000 au aphelia of new comets) as bands.
Data: OpenStax Astronomy 2e, appendix 'Physical and Orbital Data for the Planets'.
Used by content/planetary-science/solar-system-overview/architecture-of-the-solar-system.md."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, OCHRE, GREY, PALE

planets = [("Mercury", 0.39, 4879, 5.43), ("Venus", 0.72, 12104, 5.24), ("Earth", 1.00, 12756, 5.51),
           ("Mars", 1.52, 6779, 3.93), ("Jupiter", 5.20, 140000, 1.33), ("Saturn", 9.54, 117000, 0.69),
           ("Uranus", 19.19, 50700, 1.27), ("Neptune", 30.06, 49200, 1.64)]
d = Diagram(780, 330)
x0, x1, lo, hi = 50, 750, -0.6, 5.0          # log10(a / au) from 0.25 au to 100 000 au
X = lambda a: x0 + (math.log10(a) - lo) / (hi - lo) * (x1 - x0)
y = 170
for (a, b, lab, fill) in [(2.2, 3.3, "asteroid belt", PALE["ochre"]), (30, 50, "Kuiper belt", PALE["blue"]),
                          (10000, 100000, "Oort cloud (schematic)", PALE["grey"])]:
    d.box(X(a), y - 70, X(b) - X(a), 140, fill=fill, stroke="none")
    d.text((X(a) + X(b)) / 2, y + 88, lab, size=13, color=INK)
d.line([(x0, y), (x1, y)], color=GREY)
for p in [0, 1, 2, 3, 4, 5]:
    if p >= lo:
        a = 10 ** p
        d.line([(X(a), 268), (X(a), 274)])
        d.text(X(a), 288, f"{a:g}", size=12)
d.text((x0 + x1) / 2, 312, "distance from the Sun, au (logarithmic)", size=13)
for i, (n, a, D, rho) in enumerate(planets):
    r = 3 + 9 * math.sqrt(D / 140000) * 1.8
    fill = PALE["red"] if rho > 3 else PALE["blue"]
    d.node(X(a), y, r=r, fill=fill)
    up = i % 2 == 0
    d.text(X(a), y - 50 if up else y + 48, n, size=12)
    d.text(X(a), y - 34 if up else y + 64, f"{rho:g}", size=12, color=BLUE)
d.text(x0, 24, "Planets: circle size grows with diameter; number = mean density in g/cm³", size=13, anchor="start")
d.text(x0, 44, "Rocky planets (density above 3) are shaded red, giants blue", size=13, anchor="start", color=OCHRE)
d.save(__file__)
