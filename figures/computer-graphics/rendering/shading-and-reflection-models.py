"""Light, normal, mirror and viewer vectors with diffuse and Phong lobes. Used by shading-and-reflection-models."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

d = Diagram(620, 330)
ox, oy, R = 310, 280, 210
th = math.atan2(0.6, 0.8)          # light angle from the normal, as in the page's example


def at(a, r):
    """Point at angle a from the normal (positive to the right) and distance r."""
    return ox + r * math.sin(a), oy - r * math.cos(a)


d.line([(60, oy), (560, oy)], lw=2.5)
d.text(75, oy + 20, "surface", size=13, anchor="start")
angles = [math.radians(k) for k in range(-90, 91, 3)]
d.line([at(a, 0.48 * R) for a in angles], dash="5 4", color=GREEN)
lobe = [at(a, 0.8 * R * max(0, math.cos(a + th)) ** 10) for a in angles]
d.line(lobe, color=RED, lw=2)
d.line([(ox, oy), at(th, R)], color=OCHRE, lw=2, arrow=True)
d.text(*at(th, R + 36), "l (to the light)", anchor="start")
d.line([(ox, oy), at(0, R)], lw=2, arrow=True)
d.text(ox, oy - R - 16, "n = v")
d.line([(ox, oy), at(-th, R)], color=BLUE, lw=2, arrow=True)
d.text(*at(-th, R + 18), "r (mirror)", anchor="end")
d.text(ox + 108, oy - 34, "diffuse, equal in all directions", size=13, anchor="start", color=GREEN)
d.text(ox - 150, oy - 80, "Phong lobe, p = 10", size=13, anchor="end", color=RED)
d.save(__file__)
