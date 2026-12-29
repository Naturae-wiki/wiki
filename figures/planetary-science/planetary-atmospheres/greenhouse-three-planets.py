"""Emission temperature against surface temperature for Venus, Earth and Mars.

Emission temperatures are computed from the solar constant, the semi-major axis and the
Bond albedo; surface temperatures are measured global or annual averages. Used by
content/planetary-science/planetary-atmospheres/greenhouse-effect-on-terrestrial-planets.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

SIGMA, S0 = 5.67e-8, 1368.0
planets = [("Venus", 0.72, 0.70, 730, None), ("Earth", 1.00, 0.30, 288, None), ("Mars", 1.52, 0.25, 210, None)]

d = Diagram(640, 400)
x0, y0, w, h, tmax = 80, 330, 520, 270, 800
ax = d.axes(x0, y0, w, h, [], [(t / tmax, str(t)) for t in range(0, 801, 200)], ylabel="temperature (K)")
for t in range(200, 801, 200):
    d.line([ax(0, t / tmax), ax(1, t / tmax)], color="#d8d2ca", lw=0.8)
bw = 50
for i, (name, a, A, ts, rng) in enumerate(planets):
    te = ((1 - A) * S0 / a**2 / 4 / SIGMA) ** 0.25
    cx = x0 + (i + 0.5) * w / 3
    # emission temperature: dashed outline bar
    xe, ye = cx - bw - 4, y0 - te / tmax * h
    d.box(xe, ye, bw, y0 - ye, fill=PALE["blue"], stroke=BLUE, dash="5 3")
    d.text(xe + bw / 2, ye - 12, f"{te:.0f}", size=13, color=BLUE)
    # surface temperature: solid bar, or a range for Mars
    xs = cx + 4
    if ts:
        ys = y0 - ts / tmax * h
        d.box(xs, ys, bw, y0 - ys, fill=PALE["red"], stroke=RED)
        d.text(xs + bw / 2, ys - 12, f"{ts}", size=13, color=RED)
    else:
        lo, hi = (y0 - v / tmax * h for v in rng)
        d.box(xs, hi, bw, lo - hi, fill=PALE["red"], stroke=RED)
        d.text(xs + bw / 2, hi - 12, f"{rng[0]}–{rng[1]}", size=13, color=RED)
    d.text(cx, y0 + 18, name, size=14)
# legend
d.box(330, 46, 26, 16, fill=PALE["blue"], stroke=BLUE, dash="5 3")
d.text(364, 54, "emission temperature (computed)", size=13, anchor="start")
d.box(330, 72, 26, 16, fill=PALE["red"], stroke=RED)
d.text(364, 80, "surface temperature (measured)", size=13, anchor="start")
d.save(__file__)
