"""Decision chart for the page 'What is a mineral' (geology/minerals/what-is-a-mineral): the four
tests of the International Mineralogical Association definition applied in turn, with an example
of a natural material that fails each one and the name it is given instead."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREEN, PALE

tests = ["Formed by natural\ngeological processes?", "Solid where it\noccurs?",
         "Ordered atomic\narrangement (crystalline)?", "Fairly well-defined\nchemical composition?"]
fails = ["not a mineral: synthetic or biogenic\n(lab-grown corundum, seashell aragonite)",
         "not a mineral: liquid or gas\n(liquid water; native mercury is a historic exception)",
         "mineraloid: amorphous solid\n(obsidian glass, opal)",
         "not one species: an aggregate of several\nminerals is a rock (granite)"]
d = Diagram(760, 470)
x, w, h = 40, 250, 56
for i, (t, f) in enumerate(zip(tests, fails)):
    y = 30 + i * 100
    d.box(x, y, w, h, t, fill=PALE["blue"], r=6, size=14)
    d.line([(x + w, y + h / 2), (x + w + 70, y + h / 2)], arrow=True, color=RED)
    d.text(x + w + 35, y + h / 2 - 12, "no", size=13, color=RED)
    d.box(x + w + 72, y + 2, 360, h - 4, f, fill=PALE["red"], r=6, size=13)
    if i < 3:
        d.line([(x + w / 2, y + h), (x + w / 2, y + 98)], arrow=True, color=GREEN)
        d.text(x + w / 2 + 22, y + h + 21, "yes", size=13, color=GREEN)
d.line([(x + w / 2, 330 + h), (x + w / 2, 428)], arrow=True, color=GREEN)
d.text(x + w / 2 + 22, 330 + h + 21, "yes", size=13, color=GREEN)
d.box(x, 430, w, 34, "MINERAL (e.g. quartz, halite)", fill=PALE["green"], r=6, size=14, bold=True)
d.save(__file__)
