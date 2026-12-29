"""Comet tails along an orbit: at four points of an elongated orbit the straight ion tail points
directly away from the Sun, while the dust tail curves back towards the orbit behind the nucleus.
Tail lengths grow towards perihelion. Used by planetary-science/small-bodies/comets."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, OCHRE, GREY, PALE

d = Diagram(720, 400)
sx, sy = 250, 210                      # Sun at a focus
a, e = 330.0, 0.8                      # semimajor axis (px) and eccentricity
b = a * math.sqrt(1 - e * e)
def pos(nu):                           # position on the orbit at true anomaly nu, Sun at focus
    r = a * (1 - e * e) / (1 + e * math.cos(nu))
    return sx - r * math.cos(nu), sy - 0.75 * r * math.sin(nu)
orbit = [pos(math.radians(t)) for t in range(-150, 151, 3)]
d.line(orbit, color=GREY, lw=1.2, dash="5 4")
d.node(sx, sy, "", r=16, fill=PALE["ochre"], stroke=OCHRE)
d.text(sx, sy + 30, "Sun", size=14)
for nu, length in [(-118, 70), (-55, 120), (0, 150), (60, 115)]:
    t = math.radians(nu)
    x, y = pos(t)
    ux, uy = (x - sx), (y - sy)
    n = math.hypot(ux, uy); ux, uy = ux / n, uy / n
    d.line([(x, y), (x + length * ux, y + length * uy)], color=BLUE, lw=2)          # ion tail
    x2, y2 = pos(t - 0.18)                                                          # a point behind on the orbit
    vx, vy = x2 - x, y2 - y; m = math.hypot(vx, vy); vx, vy = vx / m, vy / m
    pts = [(x + s * length * 0.8 * ux + (s * s) * 0.35 * length * vx,
            y + s * length * 0.8 * uy + (s * s) * 0.35 * length * vy) for s in [i / 10 for i in range(11)]]
    d.line(pts, color=OCHRE, lw=5)                                                  # dust tail
    d.node(x, y, "", r=5, fill=INK)
arc = [pos(math.radians(t)) for t in range(-92, -79, 3)]
d.line(arc, color=INK, lw=1.8, arrow=True)
d.text(arc[-1][0] + 40, arc[-1][1] + 8, "motion", size=13)
d.box(466, 130, 246, 78, fill="none", stroke=GREY, lw=1)
d.line([(485, 152), (530, 152)], color=BLUE, lw=2)
d.text(540, 152, "ion tail: straight, anti-sunward", size=12, anchor="start")
d.line([(485, 185), (530, 185)], color=OCHRE, lw=5)
d.text(540, 185, "dust tail: broad, curved", size=12, anchor="start")
d.save(__file__)
