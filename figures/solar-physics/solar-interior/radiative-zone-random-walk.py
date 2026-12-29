"""Photon diffusion in the Sun. Left: a computed random walk in a plane, with exponentially distributed
steps of mean 1/14 of the circle's radius, from the centre to the first exit. Right: photon mean free path
1/(opacity x density) against radius.
Free paths computed from opacity and density in Model S of J. Christensen-Dalsgaard (files published with
"Solar structure and evolution", Living Reviews in Solar Physics 18, 2, 2021, CC BY 4.0).
Used by content/solar-physics/solar-interior/radiative-zone-and-photon-diffusion.md
"""
import math
import random
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

X = [0, .05, .1, .15, .2, .25, .3, .35, .4, .45, .5, .55, .6, .65, .69, .712]
MFP = [.0523, .0586, .0743, .0971, .130, .178, .251, .355, .499, .696, .959, 1.30, 1.71, 2.15, 2.45, 2.50]  # mm


def walk(seed):
    rng, x, y, pts = random.Random(seed), 0.0, 0.0, [(0.0, 0.0)]
    while math.hypot(x, y) < 1:
        s, a = rng.expovariate(14), rng.uniform(0, 2 * math.pi)
        x, y = x + s * math.cos(a), y + s * math.sin(a)
        pts.append((x, y))
    return pts


pts = walk(int(sys.argv[1]) if len(sys.argv) > 1 else 10)
print("steps:", len(pts) - 1, "exit at", pts[-1])
d = Diagram(760, 372)
cx, cy, R = 185, 186, 140
d.node(cx, cy, r=R, fill=PALE["ochre"], stroke=GREY)
(xa, ya), (xb, yb) = pts[-2:]               # cut the last step at the circle
f = next(t / 200 for t in range(201) if math.hypot(xa + (xb - xa) * t / 200, ya + (yb - ya) * t / 200) >= 1)
pts[-1] = (xa + (xb - xa) * f, ya + (yb - ya) * f)
walk_px = [(cx + R * x, cy - R * y) for x, y in pts]
d.shapes.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in walk_px)
                + f'" fill="none" stroke="{RED}" stroke-width="1.2"/>')
d.node(cx, cy, r=4, fill=INK)
ex, ey = pts[-1]
d.node(*walk_px[-1], r=4, fill=RED, stroke=RED)
d.text(cx, 20, f"{len(pts) - 1} steps to get out", 14)
d.text(cx, 352, "14 steps would do in a straight line", 13)

lo, hi = math.log10(.03), 1.0
v = lambda m: (math.log10(m) - lo) / (hi - lo)
g = d.axes(445, 318, 290, 270, [(k / 5, f"{k / 5:g}") for k in range(6)],
           [(v(m), s) for m, s in ((.05, "0.05"), (.1, "0.1"), (.5, "0.5"), (1, "1"), (5, "5"))],
           "radius / R", "mean free path (mm)", 13)
for a, b, c in ((0, .25, PALE["red"]), (.25, .712, PALE["ochre"]), (.712, 1, PALE["blue"])):
    (x0, y0), (x1, y1) = g(a, 1), g(b, 0)
    d.lines.insert(0, f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="{c}"/>')
d.line([g(x, v(m)) for x, m in zip(X, MFP)], INK, 2.2)
d.text(*g(.125, .93), "core", 13)
d.text(*g(.48, .93), "radiative zone", 13)
d.text(*g(.856, .93), "convection", 13)
d.text(*g(.856, .87), "zone", 13)
d.save(__file__)
