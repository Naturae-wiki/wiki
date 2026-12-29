"""Left: recession velocities along the line of sight in Stephan's Quintet (core value and spread from
Xu et al. 2022, new intruder from Arnaudova et al. 2024). Right: orbital decay time by dynamical
friction, t = 1.17/ln(M/m) * (M/m) * r/v, of a 3e11 solar mass galaxy in groups of two velocity
dispersions. Used by extragalactic-astronomy/groups-and-clusters/galaxy-groups."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(780, 430)
d.text(180, 16, "(a) Stephan's Quintet", bold=True)
d.text(580, 16, "(b) time to sink to the centre", bold=True)
v = lambda q: 380 - (q - 5400) / 1600 * 310
d.axes(70, 380, 260, 310, [], [((q - 5400) / 1600, q) for q in (5500, 6000, 6500, 7000)], "", "velocity (km/s)")
d.box(71, v(6765), 259, v(6595) - v(6765), fill=PALE["blue"], stroke="none", lw=0)
d.text(200, v(6680) - 34, "core: NGC 7317, 7318a, 7319", size=13)
d.node(130, v(5774), r=6, fill=RED, stroke=RED)
d.text(144, v(5774), "NGC 7318b", size=13, anchor="start")
d.line([(130, v(5774) - 12), (130, v(6595) + 4)], color=RED, arrow=True)
for i, s in enumerate(("falls in from behind,", "about 900 km/s")):
    d.text(150, v(6180) + 17 * i, s, size=13, anchor="start")
d.text(200, 404, "NGC 7320: foreground, far below this range", size=13)

G, m = 4.30091e-6, 3e11
px = lambda r: 440 + np.log10(r / 50) / np.log10(20) * 270        # 50 to 1000 kpc
py = lambda t: 380 - np.log10(t / 0.3) / np.log10(200) * 310      # 0.3 to 60 Gyr
f = lambda u: (px(u) - 440) / 270
g = lambda u: (380 - py(u)) / 310
d.axes(440, 380, 270, 310, [(f(u), u) for u in (50, 100, 200, 500, 1000)], [(g(u), u) for u in (0.3, 1, 3, 10, 30)],
       "distance from the centre (kpc)", "time (Gyr)")
def sink(r, s):
    vc = 2 ** 0.5 * s
    q = vc ** 2 * r / G / m
    return 1.17 / np.log(q) * q * r / vc * 0.9778
d.line([(440, py(13.8)), (710, py(13.8))], color=GREY, dash="2 4")
d.text(446, py(13.8) - 11, "age of the universe", size=12, anchor="start")
for s, st, r1 in ((200, None, 1000), (371, "7 4", 780)):
    rr = np.geomspace(60 if s == 200 else 50, r1, 30)
    d.line([(px(u), py(sink(u, s))) for u in rr], color=RED, lw=1.8, dash=st)
    print(s, [round(float(sink(u, s)), 2) for u in (75, 200, 493)])
d.text(px(330), py(sink(330, 200)) + 22, "σ = 200 km/s", size=13, anchor="start")
d.text(px(190), py(sink(190, 371)) - 14, "σ = 371 km/s", size=13, anchor="end")
for r, s, lab, o in ((75, 200, "compact group", (10, 8, "start")), (493, 371, "typical group", (-10, -8, "end"))):
    d.node(px(r), py(sink(r, s)), r=5, fill=BLUE, stroke=BLUE)
    d.text(px(r) + o[0], py(sink(r, s)) + o[1], lab, size=13, anchor=o[2])
d.save(__file__)
