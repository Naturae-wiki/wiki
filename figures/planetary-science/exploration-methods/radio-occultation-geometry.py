"""Geometry of a radio occultation: a ray from a spacecraft grazes a planet's atmosphere and bends.

The ray (red) leaves the spacecraft, is bent by the angle delta in the atmosphere (shaded shell, thickness
exaggerated) at closest distance r0 from the centre, and reaches Earth; a is the impact parameter, the
distance of the straight asymptote from the centre. Not to scale.
Used by content/planetary-science/exploration-methods/radio-science-and-gravity-mapping.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(720, 380)
cx, cy = 330, 245
d.node(cx, cy, r=120, fill="none", stroke=BLUE, lw=1.5, dash=None)
d.node(cx, cy, r=95, fill="none", stroke=INK, lw=2)
d.text(cx, cy + 30, "planet", size=14)
d.text(cx - 150, cy - 95, "atmosphere", size=13, color=BLUE)
# bent ray: from spacecraft at left, tangent near top at r0 = 105, then to Earth at right
y0 = cy - 105
d.box(20, y0 - 62, 70, 24, "spacecraft", fill="#ffffff", size=12)
d.line([(90, y0 - 40), (cx, y0)], color=RED, lw=2)
d.line([(cx, y0), (650, y0 + 90)], color=RED, lw=2, arrow=True)
d.text(700, y0 + 110, "to Earth", size=13, anchor="end")
# straight continuation of incoming ray (dashed) to show bending
d.line([(cx, y0), (650, y0 + 53)], color=GREY, dash="5 4")
d.text(520, y0 + 14, "undeflected path", size=12, color=GREY)
d.text(665, y0 + 68, "δ", size=16, color=RED)
# r0 marker
d.line([(cx, cy), (cx, y0)], color=INK, dash="3 3")
d.text(cx + 14, cy - 55, "r0", size=14, anchor="start")
d.node(cx, cy, r=3, fill=INK)
d.save(__file__)
