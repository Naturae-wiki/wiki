"""Decision tree of the spectroscopic classification of supernovae near maximum light: hydrogen lines
(type II, with subtypes by light curve or narrow lines), or no hydrogen (type I) split by silicon and
helium lines into Ia, Ib and Ic, with the physical mechanism of each branch.
Used by content/stellar-astronomy/evolved-stars/supernova-classification.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(720, 430)
def arrow(a, b, label="", lx=0, ly=0):
    d.line([a, b], arrow=True)
    if label:
        d.text((a[0] + b[0]) / 2 + lx, (a[1] + b[1]) / 2 + ly, label, size=12, italic=True)

d.box(270, 15, 180, 44, "spectrum near peak", fill=PALE["grey"], r=6)
d.box(60, 110, 200, 44, "hydrogen: type II", fill=PALE["blue"], r=6, size=13)
d.box(460, 110, 200, 44, "no hydrogen: type I", fill=PALE["red"], r=6, size=13)
arrow((330, 59), (180, 110), "H lines", -30, -6)
arrow((390, 59), (540, 110), "no H", 30, -6)
# type I branch
d.box(360, 210, 110, 44, "Ia", fill="#ffffff", r=6, size=16, bold=True)
d.box(490, 210, 100, 44, "Ib", fill="#ffffff", r=6, size=16, bold=True)
d.box(610, 210, 100, 44, "Ic", fill="#ffffff", r=6, size=16, bold=True)
arrow((510, 154), (415, 210), "strong Si II", -52, -4)
arrow((560, 154), (540, 210), "He I", 22, 2)
arrow((610, 154), (660, 210), "no Si, no He", 46, -4)
# type II branch
for i, (s, x) in enumerate([("II-P", 20), ("II-L", 90), ("IIn", 160), ("IIb", 230)]):
    d.box(x, 210, 60, 40, s, fill="#ffffff", r=6, size=14, bold=True)
    d.line([(160, 154), (x + 30, 210)], arrow=True)
d.text(150, 272, "plateau, linear decline, narrow lines,", size=12)
d.text(150, 290, "H fades and He appears (IIb)", size=12)
# mechanisms
d.box(20, 330, 280, 60, "core collapse of a massive star\nwith a hydrogen envelope", fill=PALE["blue"], r=6, size=13)
d.box(315, 330, 180, 60, "thermonuclear explosion\nof a white dwarf", fill=PALE["ochre"], r=6, size=13)
d.box(505, 330, 205, 60, "core collapse of a star\nstripped of H (Ib) or H and He (Ic)", fill=PALE["green"], r=6, size=12)
d.line([(150, 298), (150, 330)], arrow=True, color=GREY)
d.line([(415, 254), (405, 330)], arrow=True, color=GREY)
d.line([(600, 254), (605, 330)], arrow=True, color=GREY)
d.text(360, 415, "Types are defined by spectra; the bottom row is the physical cause.", size=12, color=GREY)
d.save(__file__)
