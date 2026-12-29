"""The microbial nitrogen cycle drawn against the oxidation state of nitrogen: fixation, ammonification,
nitrification and denitrification, with assimilation and the Haber-Bosch route.
Used by environmental-chemistry/water-and-carbon/nitrogen-and-phosphorus-cycles."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(720, 440)
top, bot = 40, 400                    # oxidation state +5 at top, -3 at bottom
y = lambda ox: top + (5 - ox) * (bot - top) / 8
d.line([(70, top - 10), (70, bot + 10)], color=GREY)
for ox in range(-3, 6):
    d.line([(64, y(ox)), (70, y(ox))], color=GREY)
    d.text(58, y(ox), f"{ox:+d}" if ox else "0", size=13, anchor="end")
d.text(20, 20, "oxidation state of N", size=13, anchor="start")

W, H = 120, 34
spec = {"NO3": (520, 5, "nitrate NO₃⁻", PALE["blue"]), "NO2": (520, 3, "nitrite NO₂⁻", PALE["blue"]),
        "N2O": (300, 1, "N₂O", PALE["grey"]), "N2": (160, 0, "N₂ (air)", PALE["ochre"]),
        "NH4": (520, -3, "ammonium NH₄⁺", PALE["green"]), "org": (240, -3, "organic N", PALE["green"])}
for x, ox, lab, f in spec.values():
    d.box(x - W / 2, y(ox) - H / 2, W, H, lab, fill=f, r=6, size=13)
c = lambda k: (spec[k][0], y(spec[k][1]))

def arrow(a, b, label, lx, ly, color=INK, dash=None):
    d.line([a, b], color=color, arrow=True, dash=dash, lw=2)
    d.text(lx, ly, label, size=13, color=color)

arrow((c("NH4")[0] + 20, c("NH4")[1] - H / 2), (c("NO2")[0] + 20, c("NO2")[1] + H / 2), "nitrification", 650, y(0), BLUE)
arrow((c("NO2")[0] + 20, c("NO2")[1] - H / 2), (c("NO3")[0] + 20, c("NO3")[1] + H / 2), "nitrification", 650, y(4), BLUE)
arrow((c("NO3")[0] - W / 2, c("NO3")[1] + 6), (c("N2O")[0] + 20, c("N2O")[1] - H / 2), "denitrification", 345, y(3.6), RED)
arrow((c("N2O")[0] - W / 2, c("N2O")[1] + 8), (c("N2")[0] + 30, c("N2")[1] - H / 2), "", 0, 0, RED)
arrow((c("N2")[0], c("N2")[1] + H / 2), (c("org")[0] - 40, c("org")[1] - H / 2), "fixation", 140, y(-1.6), GREEN)
arrow((c("org")[0] + W / 2, c("org")[1] - 6), (c("NH4")[0] - W / 2, c("NH4")[1] - 6), "ammonification", 380, y(-3) - 30, INK)
arrow((c("NH4")[0] - W / 2, c("NH4")[1] + 10), (c("org")[0] + W / 2, c("org")[1] + 10), "assimilation", 380, y(-3) + 30, GREY, dash="5 4")
d.line([(c("N2")[0] + 50, c("N2")[1] + H / 2), (c("NH4")[0] - 40, c("NH4")[1] - H / 2)], color=OCHRE, arrow=True, dash="8 4", lw=2)
d.text(430, y(-1.2), "Haber-Bosch", size=13, color=OCHRE)
d.save(__file__)
