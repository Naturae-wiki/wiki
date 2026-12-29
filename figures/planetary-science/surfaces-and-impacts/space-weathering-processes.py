"""Schematic of space weathering on an airless body: left, a column through the regolith (fine,
gardened soil over fractured bedrock); right, a single soil grain with the three agents that act on it,
micrometeoroid impacts (melt, vapour, glassy agglutinates with nanophase iron), solar wind ions (a thin
damaged rim) and galactic cosmic rays (which pass deep into the soil). Not to scale.
Used by planetary-science/surfaces-and-impacts/space-weathering-and-regolith."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(680, 400)
# left: regolith column
d.text(120, 24, "Regolith column", size=14, bold=True)
d.box(40, 50, 160, 90, "fine regolith\n(dust and sand)", fill=PALE["ochre"], size=13)
d.box(40, 140, 160, 80, "coarse ejecta,\nblocks", fill=PALE["grey"], size=13)
d.box(40, 220, 160, 120, "fractured\nbedrock", fill="#d8d2ca", size=13)
d.text(120, 362, "impacts mix the top", size=13)
d.text(120, 380, "layer: gardening", size=13)
# right: one grain
gx, gy = 470, 245
d.text(gx, 24, "One soil grain", size=14, bold=True)
d.node(gx, gy, "", r=78, fill="#ffffff", stroke=INK, lw=1.5)
d.node(gx, gy, "", r=70, fill=PALE["grey"], stroke=GREY, lw=1, )
d.text(gx, gy - 8, "crystalline", size=13)
d.text(gx, gy + 10, "interior", size=13)
d.text(gx - 112, gy + 100, "thin damaged rim", size=13, color=RED, anchor="end")
d.line([(gx - 108, gy + 96), (gx - 53, gy + 53)], color=RED, lw=1)
# solar wind arrows from upper left
for k in range(3):
    x0, y0 = 300 + k * 26, 70 + k * 10
    d.line([(x0, y0), (x0 + 60, y0 + 70)], color=RED, arrow=True)
d.text(300, 52, "solar wind ions, about 1 keV", size=13, anchor="start", color=RED)
# micrometeoroid
d.line([(640, 70), (548, 175)], color=OCHRE, lw=2.5, arrow=True)
d.text(670, 52, "micrometeoroid, ~10 km/s", size=13, anchor="end", color=OCHRE)
d.text(668, 190, "melt, vapour,", size=13, anchor="end")
d.text(668, 208, "glass with", size=13, anchor="end")
d.text(668, 226, "nanophase iron", size=13, anchor="end")
# cosmic rays
d.line([(330, 360), (610, 330)], color=BLUE, lw=1.5, dash="6 4", arrow=True)
d.text(470, 380, "cosmic rays: fast nuclei that pass far deeper", size=13, color=BLUE)
d.save(__file__)
