"""Arrival times at the Earth, on a logarithmic axis, of the light, the energetic protons and the
plasma of a solar eruption, with the systems each affects and the warning given by a monitor at L1.
Times are computed from distance over speed (1.17 au of field line for the protons).
Used by content/solar-physics/solar-activity-and-heliosphere/space-weather.md.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, PALE

AU, C = 1.496e11, 2.998e8


def proton(mev):
    """Travel time in minutes along 1.17 au of field line."""
    g = 1 + mev / 938.27
    return 1.17 * AU / (C * math.sqrt(1 - 1 / g**2)) / 60


light = AU / C / 60
cme = [AU / (v * 1e3) / 60 for v in (3000, 500)]
x0, x1, lo, hi = 40, 730, math.log10(5), math.log10(10000)
X = lambda m: x0 + (x1 - x0) * (math.log10(m) - lo) / (hi - lo)

d = Diagram(760, 372)
base = 312
d.line([(x0, base), (x1, base)])
for m, s in ((10, "10 min"), (60, "1 h"), (360, "6 h"), (1440, "1 day"), (4320, "3 days")):
    d.line([(X(m), base), (X(m), base + 7)])
    d.text(X(m), base + 20, s, size=13)
d.text((x0 + x1) / 2, base + 45, "time after the eruption (logarithmic scale)", size=13)

d.line([(X(light), 50), (X(light), 82)], color=OCHRE, lw=5)
d.text(X(light) + 12, 55, "light and X-rays: 8 min", size=14, color=OCHRE, anchor="start", bold=True)
d.text(X(light) + 12, 76, "short-wave blackout by day; no warning", size=13, anchor="start")

a, b = X(proton(100)), X(proton(10))
d.box(a, 122, b - a, 30, fill=PALE["red"], stroke=RED)
d.text(b + 12, 127, "protons, 100 to 10 MeV", size=14, color=RED, anchor="start", bold=True)
d.text(b + 12, 148, "spacecraft electronics, astronauts, polar radio", size=13, anchor="start")

a, b = X(cme[0]), X(cme[1])
d.box(a, 206, b - a, 34, "plasma cloud", fill=PALE["blue"], stroke=BLUE, color=BLUE, bold=True)
d.text(b, 190, "3000 to 500 km/s", size=13, color=BLUE, anchor="end")
d.text(a - 12, 212, "power grids, satellite drag,", size=13, anchor="end")
d.text(a - 12, 232, "navigation, aurora", size=13, anchor="end")
# L1 warning: the last 50 min of a 42 h journey at 1000 km/s
mid = X(AU / 1e6 / 60)
d.line([(mid, 276), (mid, 243)], color=INK, arrow=True)
d.text(mid - 8, 284, "L1 monitor: warning 10 to 60 min before arrival", size=13, anchor="middle")
d.save(__file__)
if __name__ == "__main__":
    print(light, proton(100), proton(10), [c / 60 for c in cme])
