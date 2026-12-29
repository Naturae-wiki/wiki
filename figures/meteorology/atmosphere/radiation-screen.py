"""Cross-section of a louvred radiation screen: white louvres reflect sunlight and block the
infrared from the ground while letting air flow past the thermometer, and the energy balance of an
unshielded sensor in sunshine. Used by the page meteorology/atmosphere/air-temperature-and-its-measurement."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(760, 380)
# screen box with louvred sides
x0, y0, w, h = 140, 90, 200, 170
d.box(x0 - 15, y0 - 20, w + 30, 7, fill="#ffffff")                     # double roof with an air gap
d.box(x0 - 15, y0 - 7, w + 30, 7, fill="#ffffff")
d.box(x0, y0 + h, w, 8, fill="#ffffff")                                 # floor
# double louvres: an inverted V sheds rain and leaves no straight view through the wall
for k in range(11):
    y = y0 + 18 + k * 14
    for xl in (x0, x0 + w - 18):
        d.line([(xl, y), (xl + 9, y - 14), (xl + 18, y)], lw=2)
d.line([(x0 + w / 2, y0), (x0 + w / 2, y0 + 70)], color=GREY)
d.box(x0 + w / 2 - 5, y0 + 70, 10, 50, fill=PALE["red"])
d.text(x0 + w / 2, y0 + 140, "thermometer", size=12)
d.line([(x0 + w / 2 - 15, y0 + h + 8), (x0 + w / 2 - 15, 330)], lw=2)   # stand
d.line([(40, 330), (440, 330)], color=GREEN, lw=3)
d.text(60, 350, "short grass", size=12, anchor="start", color=GREEN)
# sun and reflected rays
d.text(60, 30, "sunlight", size=13, color=OCHRE)
d.line([(70, 45), (140, 66)], color=OCHRE, arrow=True)
d.line([(150, 68), (210, 40)], color=OCHRE, arrow=True, dash="4,3")
d.text(225, 32, "reflected by white paint", size=12, anchor="start", color=OCHRE)
# air flow
d.line([(60, 190), (130, 190)], color=BLUE, arrow=True)
d.line([(350, 190), (420, 190)], color=BLUE, arrow=True)
d.text(60, 172, "air in", size=12, anchor="start", color=BLUE)
d.text(420, 172, "air out", size=12, anchor="end", color=BLUE)
d.text(240, 300, "louvres also hide the sensor from the hot ground", size=12, anchor="start")
# energy balance of a bare sensor
d.box(480, 80, 260, 200, fill="none", stroke=GREY)
d.text(610, 100, "bare sensor in sunshine", size=13, bold=True)
d.node(610, 175, "", r=16, fill=PALE["red"])
d.line([(530, 130), (594, 165)], color=OCHRE, arrow=True)
d.text(500, 122, "absorbed a S d", size=12, anchor="start", color=OCHRE)
d.line([(628, 168), (690, 140)], color=BLUE, arrow=True)
d.text(650, 125, "h π d ΔT", size=12, anchor="start", color=BLUE)
d.text(610, 225, "steady state:", size=12)
d.text(610, 245, "ΔT = a S / (π h)", size=13)
d.text(610, 265, "(per unit length of a rod of diameter d)", size=12)
d.save(__file__)
