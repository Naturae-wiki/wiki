"""Left: the Sun-Jupiter system in the frame rotating with Jupiter, with the triangular Lagrange points
L4 and L5 at the corners of equilateral triangles and the Trojan swarms librating around them
(schematic tadpole shapes). Right: the orbit of the centaur Chiron to scale, computed from its 50-year
period with aphelion placed at Uranus's distance, crossing Saturn's orbit. Used by
planetary-science/small-bodies/trojans-and-centaurs."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

d = Diagram(800, 400)
# left panel: rotating frame, 1 au = 30 px
cx, cy, s = 200, 210, 30
aJ = 5.20
d.node(cx, cy, "", r=12, fill=PALE["ochre"], stroke=OCHRE)
d.text(cx, cy + 24, "Sun", size=13)
jx, jy = cx + aJ * s, cy
d.node(jx, jy, "", r=7, fill=INK)
d.text(jx + 12, jy + 18, "Jupiter", size=13, anchor="start")
d.line([(cx + aJ * s * math.cos(math.radians(t)), cy - aJ * s * math.sin(math.radians(t))) for t in range(0, 361, 5)],
       color=GREY, lw=1, dash="4 4")
for sign, name in [(1, "L4"), (-1, "L5")]:
    lx, ly = cx + aJ * s * 0.5, cy - sign * aJ * s * math.sqrt(3) / 2
    d.line([(cx, cy), (lx, ly), (jx, jy)], color=BLUE, lw=1.2)
    swarm = [(cx + aJ * s * (1 + 0.06 * math.sin(math.radians(u))) * math.cos(math.radians(sign * (60 + 22 * math.cos(math.radians(u))))),
              cy - aJ * s * (1 + 0.06 * math.sin(math.radians(u))) * math.sin(math.radians(sign * (60 + 22 * math.cos(math.radians(u))))))
             for u in range(0, 361, 10)]
    d.line(swarm, color=RED, lw=2)
    d.text(lx, ly + sign * 30, name, size=14, bold=True)
d.text(cx + 40, cy - 64, "60°", size=12, color=BLUE)
d.text(200, 30, "Trojans: frame rotating with Jupiter", size=14, bold=True)
# right panel: inertial frame, 1 au = 8 px
cx2, s2 = 590, 8
a = 50 ** (2 / 3); Q = 19.19; q = 2 * a - Q; e = (Q - q) / (Q + q)
for r, lab in [(5.20, "Jupiter"), (9.54, "Saturn"), (19.19, "Uranus")]:
    d.node(cx2, cy, "", r=r * s2, fill="none", stroke=GREY, lw=1)
    if lab == "Uranus":
        d.text(cx2, cy - r * s2 - 9, lab, size=12, color=GREY)
    else:
        d.text(cx2 - 0.707 * r * s2 - 8, cy - 0.707 * r * s2 - 8, lab, size=12, color=GREY, anchor="end")
pts = []
for t in range(0, 361, 4):
    nu = math.radians(t); rr = a * (1 - e * e) / (1 + e * math.cos(nu))
    pts.append((cx2 + rr * s2 * math.cos(nu), cy + rr * s2 * math.sin(nu)))
d.line(pts, color=RED, lw=2)
d.node(cx2, cy, "", r=4, fill=OCHRE, stroke=OCHRE)
d.text(cx2 + q * s2 + 6, cy + 30, "Chiron", size=13, color=RED, anchor="start")
d.text(590, 30, "Centaur Chiron: orbit to scale", size=14, bold=True)
d.save(__file__)
