"""Domain tree of the example with its zones framed and delegations as arrows.
Page computer-networks/internet-protocols/domain-name-system."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED, GREY

d = Diagram(680, 400)
pos = {"root": (330, 40), "org": (170, 125), "example": (330, 125), "uni": (330, 210), "mail": (180, 240),
       "physics": (330, 305), "lab": (240, 360), "www": (420, 360)}
frames = [("root zone", 280, 16, 100, 48), ("zone org", 110, 101, 120, 48), ("zone example", 270, 101, 120, 48),
          ("zone uni.example", 120, 186, 270, 82), ("zone physics.uni.example", 180, 282, 300, 106)]
for s, x, y, w, h in frames:
    d.box(x, y, w, h, "", dash="6 4", r=10, stroke=GREY, fill="#faf8f4")
    d.text(500 if x + w > 240 else 98, y + 24, s, size=14, anchor="start" if x + w > 240 else "end")
nodes = {"root": "(root)", "org": "org", "example": "example", "uni": "uni", "mail": "mail", "physics": "physics",
         "lab": "lab", "www": "www"}
for a, b, deleg in (("root", "org", 1), ("root", "example", 1), ("example", "uni", 1), ("uni", "mail", 0),
                    ("uni", "physics", 1), ("physics", "lab", 0), ("physics", "www", 0)):
    (x0, y0), (x1, y1) = pos[a], pos[b]
    # drawn as thin shapes so that they lie above the frames
    p0, p1 = (x0, y0 + 14), (x1, y1 - 14)
    if (a, b) == ("uni", "mail"):
        p0, p1 = (x0 - 36, y0 + 8), (x1 + 36, y1 - 8)
    d.shapes.append(f'<path d="M{p0[0]} {p0[1]} L{p1[0]} {p1[1]}" stroke="{RED if deleg else "#2b2724"}" '
                    f'stroke-width="{2 if deleg else 1.5}"/>')
    if deleg:
        d._head(*p1, math.atan2(p1[1] - p0[1], p1[0] - p0[0]), RED)
for k, (x, y) in pos.items():
    d.box(x - 36, y - 14, 72, 28, nodes[k], fill=PALE["blue"], r=6)
d.text(345, 82, "NS", size=13, color=RED, anchor="start")
d.text(345, 167, "NS", size=13, color=RED, anchor="start")
d.text(345, 246, "NS", size=13, color=RED, anchor="start")
d.save(__file__)
