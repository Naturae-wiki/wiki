"""Layers of a thermally pulsing AGB star along the mass coordinate (not to scale), from the
degenerate carbon-oxygen core to the convective envelope, with the two burning shells, the
carbon-13 pocket and the third dredge-up. Used by
content/stellar-astronomy/evolved-stars/asymptotic-giant-branch-stars.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(760, 330)
y, h = 120, 90
d.box(20, y, 150, h, "degenerate\ncarbon-oxygen\ncore", fill=PALE["grey"], size=13)
d.box(170, y, 22, h, fill=RED)
d.box(192, y, 168, h, "helium-rich\nintershell", fill=PALE["ochre"], size=13)
d.box(300, y + 8, 50, 22, "C-13", fill="#ffffff", size=12)
d.box(360, y, 22, h, fill=BLUE)
d.box(382, y, 358, h, "convective envelope\nH, He, dredged-up C\nand s-process elements", fill=PALE["blue"], size=13)
d.line([(181, y), (181, 70)], color=RED)
d.text(181, 40, "helium-burning shell", color=RED, size=13)
d.text(181, 58, "(pulses, up to 10⁸ L_sun)", color=RED, size=12)
d.line([(371, y), (371, 90), (440, 90)], color=BLUE)
d.text(448, 90, "hydrogen-burning shell (steady between pulses)", color=BLUE, size=13, anchor="start")
d.line([(400, y + h + 30), (290, y + h + 30)], color=INK, arrow=True)
d.text(410, y + h + 30, "third dredge-up: after a pulse the envelope", size=13, anchor="start")
d.text(410, y + h + 50, "base reaches down into the intershell", size=13, anchor="start")
d.line([(20, y + h + 85), (740, y + h + 85)], color=GREY, arrow=True)
d.text(380, y + h + 103, "mass coordinate, centre to surface (not to scale)", size=13, color=INK)
d.save(__file__)
