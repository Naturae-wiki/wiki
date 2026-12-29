"""Schematic onshore-to-offshore profile for the page 'Trace fossils'
(geology/stratigraphy-and-dating/trace-fossils): the archetypal softground ichnofacies of Seilacher
from energetic shallow water to calm, usually deeper settings, with a sketch of the typical trace form in
each (vertical dwelling burrows, horizontal feeding and crawling traces, spreite, meandering
grazing trails). Horizontal and vertical scales are not to scale."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, GREY, OCHRE, PALE

d = Diagram(800, 428)
# sea floor profile
prof = [(20, 90), (150, 110), (300, 150), (420, 190), (560, 300), (780, 320)]
d.line([(20, 80), (780, 80)], color=BLUE, dash="6 4")
d.text(30, 66, "sea level", size=12, color=BLUE, anchor="start")
d.line(prof, color=INK, lw=2)
zones = [(85, "Skolithos", "shallow sands,\nhigh energy"), (225, "Cruziana", "quieter\nwater"),
         (400, "Zoophycos", "calm,\nfood buried"), (670, "Nereites", "calm, usually deep,\nthin surface food")]
for x, name, env in zones:
    # find floor depth at x
    for (x0, y0), (x1, y1) in zip(prof, prof[1:]):
        if x0 <= x <= x1:
            y = y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    d.text(x, 372, name, size=14, italic=True, bold=True)
    d.text(x, 394, env.split("\n")[0], size=12, color=GREY)
    d.text(x, 410, env.split("\n")[1], size=12, color=GREY)
    yb = y + 8
    if name == "Skolithos":
        for dx in (-20, 0, 20):
            d.line([(x + dx, y), (x + dx, y + 55)], color=OCHRE, lw=3)
    elif name == "Cruziana":
        d.line([(x - 40, yb + 10), (x - 10, yb + 6), (x + 20, yb + 14), (x + 45, yb + 8)], color=OCHRE, lw=3)
        d.line([(x - 30, yb + 30), (x, yb + 26), (x + 35, yb + 34)], color=OCHRE, lw=3)
    elif name == "Zoophycos":
        for k in range(5):
            d.line([(x - 35 + 3 * k, yb + 12 + 8 * k), (x + 35 - 3 * k, yb + 12 + 8 * k)], color=OCHRE, lw=2)
        d.line([(x, y), (x, yb + 44)], color=OCHRE, lw=2)
    else:
        pts = [(x - 60 + t, yb + 16 + 8 * math.sin(t / 6)) for t in range(0, 121, 3)]
        d.line(pts, color=OCHRE, lw=2.5)
    d.line([(x, 356), (x, yb + 62 if name != "Nereites" else yb + 40)], color=GREY, dash="2 3")
d.text(400, 30, "Water depth and distance from shore increase to the right (not to scale)", size=13)
d.save(__file__)
