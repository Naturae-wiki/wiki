"""Schematic of a bipolar active region made by a rising flux loop: loop below the surface, spots at its feet,
faculae and plage around them, arches above. Not to scale. Used by active-regions-and-faculae.md."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

Y = 235
d = Diagram(760, 400)
d.lines.append(f'<path d="M20 {Y} H740 V380 H20 Z" fill="{PALE["ochre"]}"/>')
d.lines.append(f'<path d="M20 {Y - 42} H740 V{Y} H20 Z" fill="{PALE["grey"]}"/>')
d.line([(20, Y), (740, Y)], lw=2.5)
for k in (-1, 0, 1):                                    # loop from the interior to the corona
    half, top = 130 + 16 * k, 165 + 28 * k
    foot = [q / 12 for q in range(13)]                   # 1 at the outer end, 0 at the surface
    low = 112 - 9 * k                                   # outer line turns first, so lines never cross
    legs = [(380 - half - 22 * u - 190 * u ** 7, Y + low * math.sin(math.pi * u / 2)) for u in reversed(foot)]
    arch = [(380 - half * math.cos(t), Y - top * math.sin(t)) for t in [math.pi * i / 36 for i in range(37)]]
    path = legs + arch[1:-1] + [(760 - x, y) for x, y in reversed(legs)]
    d.line(path, color=BLUE, lw=1.7)
for x, s in ((250, "+"), (510, "−")):
    d.box(x - 24, Y - 6, 48, 12, fill=INK)
    for u in (-62, -44, 44, 62):
        d.box(x + u - 6, Y - 5, 12, 10, fill="#ffffff", stroke=OCHRE, lw=2)
        d.box(x + u - 9, Y - 38, 18, 26, fill=PALE["red"], stroke=RED, lw=1.2)
    d.text(x + (50 if x < 380 else -50), Y + 26, s, size=22, bold=True)
d.text(30, Y - 64, "corona", anchor="start")
d.text(30, Y - 21, "chromosphere", anchor="start")
d.text(30, Y + 17, "photosphere", anchor="start")
d.text(30, 300, "convection zone", anchor="start")
d.line([(380, 325), (380, 270)], color=GREY, lw=2, arrow=True)
d.text(380, 345, "loop rose from here", color=INK)
d.text(660, 60, "coronal arches", color=BLUE)
d.line([(604, 62), (478, 88)], color=GREY, lw=1.2)
d.text(660, 140, "plage", color=RED, bold=True)
d.line([(646, 152), (582, 204)], color=GREY, lw=1.2)
d.text(600, 300, "facula", color=OCHRE, bold=True)
d.line([(598, 290), (574, 245)], color=GREY, lw=1.2)
d.text(690, 262, "sunspot", bold=True)
d.line([(656, 262), (538, 242)], color=GREY, lw=1.2)
d.save(__file__)
