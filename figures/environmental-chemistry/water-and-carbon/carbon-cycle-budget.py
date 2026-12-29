"""Box diagram of the main carbon reservoirs and the 2023 budget of fossil carbon: emissions split into
atmospheric growth, ocean uptake and net land uptake (values from the page's worked example).
Used by content/environmental-chemistry/water-and-carbon/carbon-cycle.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(720, 420)
d.box(250, 20, 220, 70, "Atmosphere\nabout 830 PgC (2011)", fill=PALE["blue"], r=6)
d.box(20, 170, 200, 80, "Vegetation about 480 PgC\nSoils about 1560 PgC", fill=PALE["green"], r=6)
d.box(500, 170, 200, 80, "Ocean\nmostly bicarbonate", fill=PALE["blue"], r=6)
d.box(250, 300, 220, 80, "Rocks: limestone,\nfossil fuels, mantle", fill=PALE["ochre"], r=6)
# fossil emission
d.line([(360, 300), (360, 92)], color=RED, lw=3, arrow=True)
d.text(368, 200, "fossil 10.2", anchor="start", color=RED, bold=True)
# growth label
d.text(480, 40, "+7.2 per year", anchor="start", color=INK, bold=True)
d.text(480, 60, "(3.37 ppm)", anchor="start", color=INK)
# ocean sink
d.line([(470, 75), (580, 168)], color=BLUE, lw=3, arrow=True)
d.text(560, 115, "ocean uptake 2.6", anchor="start", color=BLUE, bold=True)
# land sink
d.line([(250, 75), (140, 168)], color=GREEN, lw=3, arrow=True)
d.text(160, 115, "net land 0.4", anchor="end", color=GREEN, bold=True)
# gross exchange
d.line([(100, 168), (230, 55)], color=GREY, lw=1.5, dash="5 4", arrow=True)
d.text(20, 268, "dashed: photosynthesis and", anchor="start", color=GREY, size=12)
d.text(20, 284, "respiration, about 100 each way", anchor="start", color=GREY, size=12)
d.text(360, 404, "Fluxes in PgC per year for 2023; stocks in PgC", size=12, color=INK)
d.save(__file__)
