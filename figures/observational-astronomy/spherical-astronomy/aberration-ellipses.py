"""Aberration of starlight: left, the velocity triangle that tilts the apparent direction of a star
towards the observer's motion; right, the annual aberration paths of stars at ecliptic latitudes
90, 45 and 10 degrees, computed from the first-order formula (semi-axes 20.5 and 20.5 sin b
arcseconds). Used by observational-astronomy/spherical-astronomy/aberration-of-starlight."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY

d = Diagram(720, 360)
# left panel: velocity triangle
ox, oy = 180, 300
d.text(180, 22, "Velocity triangle (tilt exaggerated)", size=14, bold=True)
d.line([(ox, oy - 230), (ox, oy)], color=BLUE, lw=2, arrow=True)
d.text(ox - 10, oy - 150, "light, speed c", size=13, color=BLUE, anchor="end")
d.line([(ox, oy), (ox + 110, oy)], color=RED, lw=2, arrow=True)
d.text(ox + 55, oy + 20, "observer, v", size=13, color=RED)
d.line([(ox + 110, oy - 230), (ox, oy)], color=INK, lw=2, dash="6 4")
d.text(ox + 120, oy - 236, "apparent direction", size=13, anchor="start")
d.text(ox + 22, oy - 75, "α", size=15, italic=True)
d.text(ox - 10, oy - 245, "true direction", size=13, anchor="end")
d.text(180, 345, "tan α = v/c for a star at right angles", size=13)

# right panel: aberration paths
cx, cy, s = 540, 190, 6.0  # 6 px per arcsecond
k = 20.49
d.text(540, 22, "Annual paths on the sky", size=14, bold=True)
d.line([(cx - 150, cy), (cx + 150, cy)], color=GREY, lw=1)
d.line([(cx, cy - 145), (cx, cy + 145)], color=GREY, lw=1)
styles = [(90, BLUE, None), (45, GREEN, "7 4"), (10, RED, "2 3")]
for b, col, dash in styles:
    pts = [(cx + s * k * math.cos(t), cy - s * k * math.sin(math.radians(b)) * math.sin(t))
           for t in [2 * math.pi * i / 72 for i in range(73)]]
    d.line(pts, color=col, lw=2, dash=dash)
d.text(cx + 30, cy - s * k - 10, "b = 90°: circle", size=12, color=BLUE, anchor="start")
d.text(cx + 10, cy - s * k * math.sin(math.radians(45)) + 18, "b = 45°", size=12, color=GREEN, anchor="start")
d.text(cx + 60, cy - 40, "b = 10°", size=12, color=RED, anchor="start")
d.line([(cx, cy + 4), (cx + s * k, cy + 4)], color=INK, lw=1.5, arrow=True)
d.text(cx + s * k / 2, cy + 38, "20.5″", size=13)
d.text(540, 345, "horizontal: along the ecliptic; b: ecliptic latitude", size=13)
d.save(__file__)
