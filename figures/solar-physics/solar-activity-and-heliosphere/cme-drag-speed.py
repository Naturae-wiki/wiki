"""Speed against distance of CMEs under aerodynamic drag, dv/dt = -gamma |v-w| (v-w), w = 400 km/s,
gamma = 2e-11 1/m, from 20 solar radii, for three starting speeds.
Used by content/solar-physics/solar-activity-and-heliosphere/coronal-mass-ejections.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import math
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY

AU, R0, W, G = 1.496e11, 20 * 6.957e8, 400e3, 2e-11
d = Diagram(640, 330)
f = d.axes(70, 270, 460, 210, [(0, "0"), (.25, "0.25"), (.5, "0.5"), (.75, "0.75"), (1, "1")],
           [(0, "0"), (.25, "500"), (.5, "1000"), (.75, "1500"), (1, "2000")], "distance from the Sun (au)", "speed (km/s)")
d.line([f(0, .2), f(1, .2)], color=GREY, lw=1.3, dash="3 3")
for v0, c, dash in ((2000e3, RED, None), (1000e3, BLUE, "9 4"), (250e3, GREEN, "2 3")):
    u, s = v0 - W, 1 if v0 > W else -1
    t, pts, r = 0, [], R0
    while r < AU:
        pts.append(f(r / AU, (W + u / (1 + G * abs(u) * t)) / 2e6))
        t += 7200
        r = R0 + W * t + s * math.log(1 + G * abs(u) * t) / G
    d.line(pts, color=c, lw=2.4, dash=dash)
d.text(540, f(0, .355)[1], "37 h", size=13, color=RED, anchor="start")
d.text(540, f(0, .285)[1], "53 h", size=13, color=BLUE, anchor="start")
d.text(540, f(0, .165)[1], "124 h", size=13, color=GREEN, anchor="start")
d.text(557, 60, "time from", size=13)
d.text(557, 76, "20 solar radii", size=13)
d.text(557, 92, "to 1 au", size=13)
d.text(230, f(0, .06)[1], "grey line: solar wind, 400 km/s", size=13, color=INK)
d.save(__file__)
