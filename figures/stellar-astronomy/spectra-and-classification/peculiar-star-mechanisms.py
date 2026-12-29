"""Three routes to a chemically peculiar spectrum: atomic diffusion in a calm, slowly rotating
atmosphere (Am and HgMn stars), diffusion channelled by a strong magnetic field into surface
spots (Ap stars), and mass transfer from an AGB companion that is now a white dwarf (barium,
CH and extrinsic S stars). Used by
content/stellar-astronomy/spectra-and-classification/chemically-peculiar-stars.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(780, 340)
for i, title in enumerate(["Diffusion (Am, HgMn)", "Magnetic spots (Ap)", "Mass transfer (Ba, CH, S)"]):
    d.text(130 + i * 260, 24, title, size=15, bold=True)
# panel 1: atmosphere layer with arrows
d.box(20, 60, 220, 175, fill=PALE["blue"])
d.lines.insert(0, d.shapes.pop())  # background drawn under the arrows
d.text(130, 78, "calm atmosphere, slow rotation", size=12)
d.line([(100, 110), (100, 200)], color=INK, arrow=True)
d.text(105, 218, "gravity: He, Ca, Sc sink", size=12)
d.line([(180, 200), (180, 110)], color=RED, arrow=True)
d.text(180, 98, "radiation lifts", size=12, color=RED)
d.text(130, 262, "surface: some metals up,", size=13)
d.text(130, 280, "Ca and Sc down", size=13)
# panel 2: star with field and spots
d.node(390, 150, r=70, fill=PALE["ochre"])
d.lines.insert(0, d.shapes.pop())
d.line([(390, 60), (390, 240)], color=BLUE, dash="5 4")
d.text(420, 62, "magnetic axis", size=12, color=BLUE, anchor="start")
d.node(360, 110, r=14, fill=GREY)
d.node(420, 195, r=14, fill=GREY)
d.text(390, 262, "Cr, Sr, rare-earth spots;", size=13)
d.text(390, 280, "lines vary as the star turns", size=13)
# panel 3: binary
d.node(560, 150, r=46, fill=PALE["red"], label="AGB")
d.node(700, 150, r=26, fill=PALE["green"], label="star")
d.line([(608, 145), (672, 145)], color=OCHRE, arrow=True, lw=2.5)
d.text(640, 118, "C, s-elements", size=12, color=OCHRE)
d.text(650, 262, "later: white dwarf + star", size=13)
d.text(650, 280, "rich in Ba and C", size=13)
d.save(__file__)
