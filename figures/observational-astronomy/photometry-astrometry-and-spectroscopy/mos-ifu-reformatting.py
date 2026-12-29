"""Schematic of how multi-object and integral-field spectrographs reformat the focal plane onto a
spectrograph slit: scattered targets fed by fibres (top), and a contiguous 3 by 3 field cut into spaxels
lined up along a pseudo-slit (bottom). Each slit element becomes one spectrum on the detector.
Used by content/observational-astronomy/photometry-astrometry-and-spectroscopy/multi-object-and-integral-field-spectroscopy.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(720, 420)
# MOS
d.text(110, 20, "Focal plane: targets", bold=True)
d.box(20, 35, 180, 150, fill=PALE["grey"])
pts = [(50, 60), (150, 75), (90, 120), (170, 160), (40, 165)]
for i, (x, y) in enumerate(pts):
    d.node(x, y, str(i + 1), r=11, fill="#ffffff", size=12)
    d.line([(x + 11, y), (330, 50 + 26 * i)], color=BLUE, lw=1.2)
d.text(300, 20, "fibres", color=BLUE, bold=True)
d.box(330, 40, 24, 135, fill=PALE["blue"])
d.text(342, 192, "pseudo-slit", size=12)
for i in range(5):
    y = 50 + 26 * i
    d.line([(354, y), (440, y)], color=GREY, lw=1, arrow=True)
    d.box(450, y - 7, 250, 14, fill=PALE["ochre"], lw=1)
    d.text(460, y, str(i + 1), anchor="start", size=12)
d.text(575, 20, "one spectrum per target", bold=True)
# IFU
d.text(110, 225, "Contiguous field: 3 x 3 spaxels", bold=True)
labels = "abcdefghi"
for k in range(9):
    r, c = divmod(k, 3)
    d.box(50 + 40 * c, 245 + 40 * r, 40, 40, labels[k], fill=PALE["green"], size=13)
d.line([(180, 305), (320, 305)], color=GREEN, lw=1.5, arrow=True)
d.text(250, 290, "reformat", color=GREEN, size=12)
for k in range(9):
    d.box(330, 240 + 15 * k, 24, 15, fill=PALE["green"], lw=1)
    d.line([(354, 247 + 15 * k), (440, 247 + 15 * k)], color=GREY, lw=0.8)
    d.box(450, 241 + 15 * k, 250, 12, fill=PALE["ochre"], lw=1)
    d.text(460, 247 + 15 * k, labels[k], anchor="start", size=12)
d.text(575, 395, "spectra rebuilt into a cube (x, y, wavelength)", size=12)
d.save(__file__)
