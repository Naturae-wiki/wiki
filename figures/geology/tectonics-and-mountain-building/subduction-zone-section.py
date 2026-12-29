"""Cross-section of an ocean-continent subduction zone, drawn to the geometry of the page's example.

Scale 1 px = 1 km in both directions; depths are counted from the trench floor (the volcano is enlarged).
The sea floor lies 4 km above the trench floor, the land about 8 km above it. The slab dips at 45 degrees below 40 km;
the arc stands above the point where the top of the slab is 100 km deep.
Crosses mark earthquakes of the Wadati-Benioff zone along the slab (positions illustrative); wavy arrows mark water released by
dehydration rising into the mantle wedge above.
Used by content/geology/tectonics-and-mountain-building/subduction-zones.md.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(660, 370)
Y0, XT = 52, 140              # level of the trench floor y, trench x
T = 80                        # slab thickness, km
D1, D2 = math.radians(15), math.radians(45)
XB = XT + 40 / math.tan(D1)   # the dip changes where the slab top is 40 km deep


def slab_top(z):
    return XT + z / math.tan(D1) if z <= 40 else XB + (z - 40) / math.tan(D2)


def poly(pts, fill):
    d.shapes.append('<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
                    + f' Z" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')


def shaft(pts, color):        # line on top of the filled shapes
    d.shapes.append('<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
                    + f'" fill="none" stroke="{color}" stroke-width="1.5"/>')
    d.line(pts, color=color, arrow=True)


# lower edge: parallel to the top at distance T, corners on the bisectors
b1 = (XT - T * math.tan(D1 / 2), Y0 + T)
m = (D1 + D2) / 2
r = T / math.cos((D2 - D1) / 2)
b2 = (XB - r * math.sin(m), Y0 + 40 + r * math.cos(m))
zend = 290
e = (slab_top(zend), Y0 + zend)
f = (e[0] - T * math.sin(D2), e[1] + T * math.cos(D2))
k = 368 - f[1]                # keep the lower corner inside the picture
f = (f[0] + k, f[1] + k)
e = (e[0] + k, e[1] + k)
poly([(20, Y0 - 4), (XT - 45, Y0 - 4), (XT, Y0), (XB, Y0 + 40), e, f, b2, b1, (20, Y0 + T)], PALE["blue"])
# overriding plate and the accretionary wedge at its tip
xa = slab_top(100)
xw = slab_top(18)
poly([(xw + 12, Y0 - 7), (xw, Y0 + 18), (slab_top(35), Y0 + 35), (650, Y0 + 35), (650, Y0 - 9), (xa + 16, Y0 - 9),
      (xa, Y0 - 21), (xa - 16, Y0 - 9)], PALE["ochre"])
poly([(XT, Y0), (xw, Y0 + 18), (xw + 12, Y0 - 7)], PALE["green"])
d.text(xa, Y0 - 32, "volcanic arc", size=13)
d.text(XT, 14, "trench", size=13)
shaft([(XT, 22), (XT, Y0 - 3)], INK)
d.text(66, Y0 + 40, "oceanic plate", size=13)
d.text(530, Y0 + 13, "overriding plate", size=13)
d.text(172, 26, "accretionary wedge", size=13, anchor="start")
shaft([(196, 34), (190, Y0 + 1)], INK)
# earthquakes, 6 km inside the slab
for z in (15, 30, 55, 85, 120, 170, 225):
    a = D1 if z <= 40 else D2
    d.text(slab_top(z) - 6 * math.sin(a), Y0 + z + 6 * math.cos(a), "+", size=14, color=RED, bold=True)
# water released by the slab
for z in (80, 110, 140):
    x = slab_top(z) + 8
    d.line([(x, Y0 + z), (x + 6, Y0 + z - 14), (x + 2, Y0 + z - 27), (x + 8, Y0 + z - 40)], color=BLUE, arrow=True)
d.text(xa + 95, Y0 + 90, "water released from slab", size=13, color=BLUE, anchor="start")
d.text(xa + 95, Y0 + 108, "lowers melting point of wedge", size=13, color=BLUE, anchor="start")
d.text(xa + 150, Y0 + 170, "+ earthquakes of the", size=13, color=RED, anchor="start")
d.text(xa + 150, Y0 + 188, "Wadati-Benioff zone", size=13, color=RED, anchor="start")
d.save(__file__)
