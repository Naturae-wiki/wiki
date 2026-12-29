"""Forces on an oceanic plate as part of mantle convection, schematic cross-section (not to scale).

A plate forms at a ridge, thickens as it cools and sinks at a trench as a slab. Arrows show ridge push
(gravity sliding off the elevated ridge), slab pull (weight of the dense slab), basal drag at the plate's
base, resistance of the mantle to the sinking slab, and the return flow of the mantle that closes the cell.
Used by content/geology/tectonics-and-mountain-building/mantle-convection-and-plate-driving-forces.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(660, 330)
# plate: thin at ridge (x=80), thick near trench (x=470), then slab dipping down-right
top = [(80, 80), (470, 92)]
bot = [(80, 86), (200, 110), (330, 124), (470, 132)]
slab_top = [(470, 92), (520, 120), (580, 220), (610, 300)]
slab_bot = [(470, 132), (500, 150), (550, 240), (575, 300)]
pts = top + slab_top[1:] + list(reversed(slab_bot)) + list(reversed(bot))
d.shapes.append('<path d="M' + " L".join(f"{x} {y}" for x, y in pts) + ' Z" fill="%s" stroke="%s" stroke-width="1.5"/>' % (PALE["blue"], INK))
d.text(70, 60, "ridge", size=13, anchor="start")
d.text(470, 70, "trench", size=13)
d.text(300, 108, "oceanic plate", size=13)
# forces
d.line([(110, 75), (190, 75)], color=RED, lw=4, arrow=True)
d.text(150, 60, "ridge push", size=13, color=RED)
d.line([(612, 215), (634, 268)], color=RED, lw=4, arrow=True)
d.text(600, 196, "slab pull", size=13, color=RED, anchor="start")
d.line([(380, 150), (320, 150)], color=BLUE, lw=1.5, arrow=True)
d.text(350, 167, "basal drag (either sign)", size=13, color=BLUE)
d.line([(560, 300), (548, 270)], color=BLUE, lw=1.5, arrow=True)
d.text(470, 312, "slab resistance", size=13, color=BLUE)
# mantle return flow
d.line([(520, 300), (300, 280), (110, 230), (60, 140)], color=GREY, lw=1.5, dash="6 4", arrow=True)
d.text(290, 305, "mantle return flow", size=13, color=GREY)
d.text(330, 20, "driving forces (thick arrows), resisting forces (thin arrows)", size=12, color=INK)
d.save(__file__)
