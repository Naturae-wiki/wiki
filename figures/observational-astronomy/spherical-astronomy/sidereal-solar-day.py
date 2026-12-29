"""Top view of Earth on its orbit on two successive days, showing why the solar day is longer
than the sidereal day. On day 1 the Sun and a distant star lie in the same direction. After one
turn relative to the star (day 2) the star direction is unchanged but the Sun's direction has
moved by the orbital advance (exaggerated here), so Earth must turn that much further.
Used by content/observational-astronomy/spherical-astronomy/sidereal-time.md."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(660, 400)
sx, sy, R = 330, 330, 240
d.node(sx, sy, "Sun", r=30, fill=PALE["ochre"], size=13)
pts = [(sx + R * math.cos(math.radians(a)), sy - R * math.sin(math.radians(a))) for a in range(55, 126, 2)]
d.line(pts, color=GREY, dash="5 4")


def pos(a):
    return sx + R * math.cos(math.radians(a)), sy - R * math.sin(math.radians(a))


e1, e2 = pos(115), pos(75)
star = ((sx - e1[0]) / R, (sy - e1[1]) / R)          # unit vector, same on both days
for (ex, ey), lab, dx in ((e1, "day 1", -40), (e2, "day 2", 40)):
    d.node(ex, ey, "", r=16, fill=PALE["blue"])
    d.text(ex + dx, ey - 20, lab, size=13)
    # star direction drawn beyond Earth, offset so it does not hide the Sun line
    d.line([(ex + 18 * star[0], ey + 18 * star[1]), (ex + 95 * star[0], ey + 95 * star[1])],
           color=BLUE, arrow=True, dash="6 3")
ux, uy = (sx - e2[0]) / R, (sy - e2[1]) / R
d.line([(e2[0] + 18 * ux, e2[1] + 18 * uy), (e2[0] + 95 * ux, e2[1] + 95 * uy)], color=RED, arrow=True)
d.text(e2[0] - 75, e2[1] + 85, "to Sun", size=13, color=RED)
d.text(e2[0] + 105, e2[1] + 90, "to star (dashed)", size=13, color=BLUE)
d.text(e1[0] - 60, e1[1] + 70, "Sun and star", size=13)
d.text(e1[0] - 60, e1[1] + 87, "in line", size=13)
d.text(sx, 30, "orbital advance about 1° per day (exaggerated)", size=13, color=GREY)
d.text(sx, 375, "the gap between the two arrows on day 2 is the extra rotation of a solar day", size=13)
d.save(__file__)
