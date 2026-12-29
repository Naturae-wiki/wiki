"""Single-degenerate and double-degenerate routes to a type Ia supernova, side by side,
ending in the same carbon-oxygen white dwarf explosion that leaves no remnant.
Used by content/stellar-astronomy/evolved-stars/type-ia-supernovae.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(760, 400)
d.text(190, 22, "Single degenerate", size=16, bold=True)
d.text(570, 22, "Double degenerate", size=16, bold=True)
# single degenerate: WD + non-degenerate donor, stream
d.node(110, 95, "", r=48, fill=PALE["red"])
d.text(110, 95, "donor star", size=13)
d.node(270, 95, "", r=12, fill=PALE["blue"])
d.text(270, 125, "C-O white dwarf", size=13)
d.line([(158, 95), (255, 95)], color=RED, arrow=True)
d.text(205, 80, "H or He", size=12, color=RED)
d.box(40, 160, 300, 62, "accretes until near 1.4 M_sun\ncarbon ignites in the dense centre", fill=PALE["grey"], size=13)
# double degenerate
d.node(510, 95, "", r=13, fill=PALE["blue"])
d.node(630, 95, "", r=11, fill=PALE["blue"])
d.text(570, 135, "two white dwarfs", size=13)
d.line([(570, 58), (570, 74)], color=GREY)
d.text(570, 48, "orbit shrinks by gravitational waves", size=12, color=GREY)
d.line([(527, 95), (612, 95)], dash="4 4", color=GREY)
d.box(420, 160, 300, 62, "merger or collision, or a detonation\nwhile still separate", fill=PALE["grey"], size=13)
for x in (190, 570):
    d.line([(x, 222), (x, 268)], arrow=True)
d.box(180, 272, 400, 60, "thermonuclear explosion of the white dwarf\nabout 10^44 J, no compact remnant", fill=PALE["ochre"], size=14)
d.line([(190, 245), (180, 272)], color="none")
d.text(380, 362, "ejecta: iron-group elements inside (mostly nickel-56), silicon, sulfur, calcium outside", size=13)
d.text(380, 384, "no hydrogen in the spectrum near peak brightness", size=13)
d.save(__file__)
