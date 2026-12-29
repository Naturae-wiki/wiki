"""Block diagram of the three families of in situ planetary instruments: the sample chain from
acquisition through processing to an analytical instrument, contact and stand-off instruments that
read rock surfaces directly, and geophysical sensors that measure the interior from one spot.
Used by planetary-science/exploration-methods/in-situ-planetary-instruments."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, GREEN, OCHRE, PALE

d = Diagram(720, 370)
d.text(20, 24, "1  Sample chain: material is brought to the instrument", size=14, anchor="start", bold=True)
row = [("drill, scoop\nor gas inlet", PALE["ochre"]), ("sieve, portion,\nheat or dissolve", PALE["ochre"]),
       ("separate\n(e.g. gas\nchromatograph)", PALE["blue"]), ("analyse\n(mass spectrometer,\nX-ray diffraction)", PALE["blue"])]
x = 20
for i, (s, c) in enumerate(row):
    d.box(x, 46, 150, 70, s, fill=c, size=13, r=6)
    if i < len(row) - 1:
        d.line([(x + 150, 81), (x + 175, 81)], arrow=True)
    x += 175
d.text(20, 152, "2  Contact and stand-off: the instrument goes to the rock", size=14, anchor="start", bold=True)
d.box(20, 174, 325, 62, "arm-mounted contact sensors\n(X-ray, gamma-ray, microscope)", fill=PALE["green"], size=13, r=6)
d.box(375, 174, 325, 62, "mast instruments at metres\n(laser spectroscopy, cameras)", fill=PALE["green"], size=13, r=6)
d.text(20, 272, "3  Geophysics: the interior is sensed from one spot", size=14, anchor="start", bold=True)
d.box(20, 294, 210, 62, "seismometer\n(waves from quakes, impacts)", fill=PALE["grey"], size=13, r=6)
d.box(250, 294, 210, 62, "heat-flow probe\n(temperature gradient)", fill=PALE["grey"], size=13, r=6)
d.box(480, 294, 220, 62, "meteorology and radio\n(pressure, wind, rotation)", fill=PALE["grey"], size=13, r=6)
d.save(__file__)
