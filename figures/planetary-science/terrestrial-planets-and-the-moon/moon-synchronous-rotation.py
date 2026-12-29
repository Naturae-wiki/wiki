"""Synchronous rotation of the Moon: the Moon drawn at four points of its orbit around the Earth,
with a marker on its near side that always points at the Earth, so the Moon turns once per orbit.
Not to scale. Used by planetary-science/terrestrial-planets-and-the-moon/the-moon."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(640, 470)
cx, cy, R = 320, 215, 140
# orbit as a dashed polygon approximating a circle
pts = [(cx + R * math.cos(t / 60 * 2 * math.pi), cy + R * math.sin(t / 60 * 2 * math.pi)) for t in range(61)]
d.line(pts, color=GREY, dash="5 4")
d.node(cx, cy, "Earth", r=34, fill=PALE["blue"], stroke=BLUE, size=14)
labels = {0: "day 0", 90: "day 6.8", 180: "day 13.7", 270: "day 20.5"}
for ang in (0, 90, 180, 270):
    a = math.radians(ang)
    mx, my = cx + R * math.cos(a), cy - R * math.sin(a)
    d.node(mx, my, "", r=20, fill=PALE["grey"], stroke=INK)
    # near-side marker: arrow from Moon centre towards Earth
    ux, uy = (cx - mx) / R, (cy - my) / R
    d.line([(mx, my), (mx + 17 * ux, my + 17 * uy)], color=RED, lw=2.5, arrow=True)
    off = 46
    tx, ty = mx + off * math.cos(a), my - off * math.sin(a)
    anchor = "start" if ang == 0 else ("end" if ang == 180 else "middle")
    if ang == 0:
        tx -= 12
    if ang == 180:
        tx += 12
    d.text(tx, ty, labels[ang], size=13, anchor=anchor)
# direction of motion arrow along the orbit
arc = [(cx + (R + 22) * math.cos(math.radians(t)), cy - (R + 22) * math.sin(math.radians(t))) for t in range(30, 61, 5)]
d.line(arc, color=INK, arrow=True)
d.text(cx + 150, cy - 160, "orbital motion", size=13, anchor="start")
d.text(320, 430, "Red arrow: a fixed point on the near side. It faces Earth all the way round,", size=13)
d.text(320, 452, "so the Moon spins once (27.3 days) in each orbit (27.3 days). Not to scale.", size=13)
d.save(__file__)
