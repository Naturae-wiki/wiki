"""Why one cloud is a bright prominence at the limb and a dark filament on the disc: two lines of sight,
and the emergent intensity against optical depth, I/I0 = exp(-t) + (1 - exp(-t))/2 and (1 - exp(-t))/2.
Used by content/solar-physics/solar-magnetism/prominences-and-filaments.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import math
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

d = Diagram(720, 345)
d.text(180, 20, "Two lines of sight", bold=True)
cx, cy, R = 40, 215, 115
arc = [(cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a))) for a in range(-90, 91, 6)]
d.shapes.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in arc) + f' Z" fill="{PALE["ochre"]}" stroke="{OCHRE}" stroke-width="1.5"/>')
d.text(82, 270, "Sun", size=14)
for a in (90, 12):                                        # clouds at the limb and on the disc
    x, y = cx + (R + 16) * math.cos(math.radians(a)), cy - (R + 16) * math.sin(math.radians(a))
    if a == 90:
        x = cx + 10
    d.node(x, y, r=9, fill=PALE["red"], stroke=RED)
    d.line([(x + 14, y), (322, y)], lw=2, arrow=True)
    if a == 90:
        d.text(200, y - 14, "prominence: dark sky behind", size=13)
    else:
        d.line([(cx + R * math.cos(math.radians(a)) - 34, y), (x - 11, y)], color=OCHRE, lw=2, arrow=True)
        d.text(252, y - 26, "filament:", size=13)
        d.text(252, y - 11, "bright disc behind", size=13)
d.text(322, 96, "to the observer", size=13, anchor="end", italic=True)

f = d.axes(420, 270, 260, 210, [(0, "0"), (.25, "1"), (.5, "2"), (.75, "3"), (1, "4")],
           [(0, "0"), (.5, "0.5"), (1, "1")], "optical depth of the cloud")
d.text(550, 20, "Brightness relative to the disc", bold=True)
T = [i * .2 for i in range(21)]
d.line([f(0, .5), f(1, .5)], color=GREY, lw=1, dash="3 3")
d.line([f(t / 4, math.exp(-t) + .5 * (1 - math.exp(-t))) for t in T], color=BLUE, lw=2.2, dash="8 4")
d.line([f(t / 4, .5 * (1 - math.exp(-t))) for t in T], color=RED, lw=2.2)
d.text(500, 104, "filament on the disc", size=13, color=BLUE, anchor="start")
d.text(510, 232, "prominence at the limb", size=13, color=RED, anchor="start")
d.save(__file__)
