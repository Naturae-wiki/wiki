"""Airy and Pratt models of isostasy, drawn to scale from the worked example of the page.

Airy: crust of one density 2800 kg/m3 floating on mantle of 3300 kg/m3; a normal column 35 km thick, and a
mountain 3 km high whose root extends 3 * 2800 / 500 = 16.8 km deeper. Pratt: columns end at a common
compensation depth (here 100 km below sea level) and higher columns are less dense (rho = 2800 * 100 / (100 + h)).
Used by content/geology/tectonics-and-mountain-building/isostasy.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

S = 3.0          # pixels per km
d = Diagram(660, 330)
top = 40         # y of 3 km above sea level
y0 = top + 3 * S  # sea level
# Airy
d.text(150, 18, "Airy: same density, different thickness", size=13, bold=True)
x = 40
d.box(x, y0, 100, 35 * S, "2800", fill=PALE["ochre"], size=13)
d.box(x + 100, top, 100, (3 + 35 + 16.8) * S, "2800", fill=PALE["ochre"], size=13)
d.box(x, y0 + 35 * S, 100, 16.8 * S + 30, "mantle 3300", fill=PALE["grey"], size=13)
d.box(x + 100, top + (3 + 35 + 16.8) * S, 100, 30, "", fill=PALE["grey"])
d.line([(x, y0 + 35 * S), (x + 240, y0 + 35 * S)], color=GREY, dash="4 3")
d.text(x + 245, y0 + 35 * S, "35 km", size=12, anchor="start")
d.text(x + 245, top + 54.8 * S, "root 16.8 km", size=12, anchor="start")
d.text(x + 150, top - 10, "+3 km", size=12)
d.text(x + 50, y0 - 10, "0 km", size=12)
# Pratt
d.text(500, 18, "Pratt: same depth, different density", size=13, bold=True)
x = 380
yb = 255
for i, h in enumerate((0, 1.5, 3)):
    rho = 2800 * 100 / (100 + h)
    d.box(x + 85 * i, y0 - h * S, 85, yb - (y0 - h * S), f"{rho:.0f}", fill=PALE["ochre"], size=13)
    d.text(x + 85 * i + 42.5, y0 - h * S - 10, f"+{h:g} km" if h else "0 km", size=12)
d.line([(x - 10, yb), (x + 265, yb)], color=INK, dash="4 3")
d.text(x + 128, yb + 16, "compensation depth (100 km)", size=12)
d.text(330, 312, "densities in kg/m³; Airy panel to scale, Pratt panel compressed vertically", size=12, color=GREY)
d.save(__file__)
