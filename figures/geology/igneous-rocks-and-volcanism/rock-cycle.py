"""The rock cycle as a diagram: magma, igneous, sedimentary and metamorphic rock, and
sediment, linked by the processes that turn one into another, including the short cuts.
Used by geology/igneous-rocks-and-volcanism/rock-cycle."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

d = Diagram(720, 440)
B = {"magma": (300, 380, PALE["red"]), "igneous": (90, 210, PALE["ochre"]),
     "sediment": (300, 50, PALE["blue"]), "sedimentary": (580, 120, PALE["green"]),
     "metamorphic": (580, 330, PALE["grey"])}
names = {"magma": "Magma", "igneous": "Igneous rock", "sediment": "Sediment",
         "sedimentary": "Sedimentary rock", "metamorphic": "Metamorphic rock"}
W, H = 160, 46
for k, (x, y, f) in B.items():
    d.box(x - W / 2, y - H / 2, W, H, names[k], fill=f, r=8, size=15, bold=True)
def arr(a, b, label, lx, ly, color=INK, dash=None):
    d.line([a, b], color=color, arrow=True, dash=dash)
    d.text(lx, ly, label, size=13, color=color)
arr((240, 357), (120, 235), "cooling and", 130, 300); d.text(130, 316, "crystallisation", size=13)
arr((110, 186), (225, 66), "weathering,", 120, 110); d.text(120, 126, "erosion", size=13)
arr((382, 62), (500, 106), "burial,", 470, 62); d.text(470, 78, "cementation", size=13)
arr((580, 145), (580, 305), "heat and", 650, 215); d.text(650, 231, "pressure", size=13)
arr((500, 345), (382, 375), "melting", 450, 392)
arr((520, 310), (360, 75), "uplift, erosion", 365, 200, color=BLUE, dash="6 4")
arr((170, 220), (500, 318), "heat and pressure", 300, 300, color=BLUE, dash="6 4")
d.text(360, 428, "Solid arrows: main loop. Dashed arrows: two of the short cuts.", size=13)
d.save(__file__)
