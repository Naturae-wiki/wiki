"""The feedback loop between a black hole and the gas around it, page
extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/agn-feedback."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

d = Diagram(680, 330)
W, H = 200, 62
B = {"gas": (30, 40, "Hot gas around\nthe galaxy"), "cold": (450, 40, "Cold gas in\nthe galaxy"),
     "bh": (450, 220, "Black hole accretes"), "out": (30, 220, "Jets, winds, light")}
F = {"gas": "red", "cold": "blue", "bh": "grey", "out": "ochre"}
for k, (x, y, t) in B.items():
    d.box(x, y, W, H, t, fill=PALE[F[k]], r=8, size=15)
d.line([(230, 71), (448, 71)], color=BLUE, lw=2.5, arrow=True)
d.text(339, 54, "cools and falls in", size=14)
d.line([(550, 102), (550, 218)], color=BLUE, lw=2.5, arrow=True)
d.text(562, 160, "small part", size=14, anchor="start")
d.line([(450, 251), (232, 251)], lw=2.5, arrow=True)
d.text(341, 234, "about 0.1 of mc²", size=14)
d.line([(130, 220), (130, 104)], color=RED, lw=2.5, arrow=True, dash="7 4")
d.text(142, 150, "heating slows cooling", size=14, anchor="start")
d.text(142, 170, "(maintenance)", size=14, anchor="start")
d.line([(232, 226), (446, 106)], color=RED, lw=2.5, arrow=True, dash="7 4")
d.text(385, 168, "expulsion", size=14, anchor="start")
d.text(385, 188, "(ejective)", size=14, anchor="start")
d.text(340, 310, "Solid: gas feeds the black hole, which releases energy. Dashed: the energy acts back on the gas.", size=13)
d.save(__file__)
