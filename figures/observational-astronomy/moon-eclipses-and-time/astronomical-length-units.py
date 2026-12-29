"""Astronomical length units on one logarithmic scale, in metres: Earth radius, nominal solar radius,
astronomical unit, light year, parsec, kiloparsec and megaparsec, each placed at its computed value.
Used by observational-astronomy/moon-eclipses-and-time/astronomical-units-and-constants."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, RED, GREY

AU = 149_597_870_700.0
PC = 648_000 / math.pi * AU
LY = 299_792_458 * 365.25 * 86_400
units = [("Earth radius", 6.3781e6), ("Sun radius", 6.957e8), ("au", AU), ("light year", LY),
         ("parsec", PC), ("kpc", 1e3 * PC), ("Mpc", 1e6 * PC)]

d = Diagram(760, 215)
x0, x1, lo, hi = 50, 720, 6, 24
X = lambda e: x0 + (e - lo) / (hi - lo) * (x1 - x0)
y = 150
d.line([(x0, y), (x1, y)], lw=2)
for e in range(lo, hi + 1, 2):
    d.line([(X(e), y), (X(e), y + 6)])
    d.text(X(e), y + 20, "10" + str(e).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")), size=13)
d.text((x0 + x1) / 2, y + 48, "length in metres (logarithmic scale)", size=13)
for i, (name, v) in enumerate(units):
    e = math.log10(v)
    up = 40 if i % 2 == 0 else 85
    d.line([(X(e), y), (X(e), y - up + 12)], color=BLUE)
    d.node(X(e), y, r=4, fill=BLUE, stroke=BLUE)
    dx = 22 if name == "parsec" else 0
    d.text(X(e) + dx, y - up, name, size=13, color=INK)
d.text(380, 22, "Units of length used in astronomy", size=14, bold=True)
d.save(__file__)
