"""Outer radius of each giant planet's ring system, in planetary radii, against the fluid Roche
limit for icy particles of density 1000 kg/m^3 computed from each planet's mean density.
Used by content/planetary-science/planetary-rings/planetary-ring-systems.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, RED, GREY, PALE

planets = [("Jupiter", 1300, 1.8), ("Saturn", 700, 2.3), ("Uranus", 1300, 2.0), ("Neptune", 1600, 2.5)]
d = Diagram(660, 330)
x0, x1, r0, r1 = 150, 610, 1.0, 3.0
X = lambda r: x0 + (r - r0) / (r1 - r0) * (x1 - x0)
for i, (name, rho, rout) in enumerate(planets):
    y = 60 + i * 55
    roche = 2.44 * (rho / 1000) ** (1 / 3)
    d.text(x0 - 14, y, name, anchor="end")
    d.box(X(1.0) - 4, y - 12, 4, 24, fill=PALE["grey"], stroke=INK, lw=1)
    d.box(X(1.0), y - 7, X(rout) - X(1.0), 14, fill=PALE["blue"], stroke=BLUE, lw=1)
    d.line([(X(roche), y - 18), (X(roche), y + 18)], color=RED, lw=2.5, dash="5,3")
    d.text(X(roche) + 6, y - 17, f"Roche {roche:.2f}", size=12, color=RED, anchor="start")
yb = 60 + 4 * 55 - 10
d.axes(x0, yb, x1 - x0, 0, [((r - r0) / (r1 - r0), f"{r:.1f}") for r in (1.0, 1.5, 2.0, 2.5, 3.0)], [],
       xlabel="distance from planet centre (planetary radii)")
d.text(x0, 22, "Bar: rings out to their outer edge.  Dashed: fluid Roche limit for ice.", size=13, anchor="start", color=GREY)
d.save(__file__)
