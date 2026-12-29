"""Stars of one tidal shell in the plane of projected radius and line-of-sight velocity: radial orbits that
turn round at 17.8 kpc in a field with circular speed 250 km/s there (constant gravity near the edge).
The straight lines are the edges derived in the text. Used by the page andromeda-galaxy."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, INK, RED, BLUE

rs, V = 17.8, 250.0
g = V**2 / rs
rng = np.random.default_rng(3)
# time from turnaround uniform, positions spread evenly over the sphere
u = rng.uniform(-1, 1, 700)
r = rs - 4.0 * u**2
v = np.sign(u) * np.sqrt(2 * g * (rs - r))
mu = rng.uniform(-1, 1, 700)
R, vlos = r * np.sqrt(1 - mu**2), v * mu
k = R > 14
d = Diagram(640, 400)
X = lambda x: 80 + (x - 14) * 122
Y = lambda y: 175 - y * 2.3
dots = "".join(f"M{X(a):.0f} {Y(b):.0f}h0" for a, b in zip(R[k], vlos[k]))
d.shapes.append(f'<path d="{dots}" stroke="{BLUE}" stroke-width="4" stroke-linecap="round" fill="none"/>')
for s in (1, -1):
    d.line([(X(14), Y(s * V / rs * (rs - 14))), (X(rs), Y(0))], RED, 2)
d.line([(X(14), Y(65)), (X(14), Y(-65)), (X(18.4), Y(-65))], INK, 1.2)
for x in (14, 15, 16, 17, 18):
    d.line([(X(x), Y(-65)), (X(x), Y(-65) + 5)], INK, 1.2); d.text(X(x), Y(-65) + 17, x, 13)
for y in (-60, -30, 0, 30, 60):
    d.line([(X(14) - 5, Y(y)), (X(14), Y(y))], INK, 1.2)
    d.text(X(14) - 9, Y(y), str(y).replace("-", "\u2212"), 13, anchor="end")
d.text(350, 372, "projected distance from the centre R (kpc)", 14)
d.text(84, 14, "line-of-sight velocity (km/s)", 14, anchor="start")
d.text(X(16.35), Y(36), "slope 14 km/s per kpc", 14, RED, "start")
d.text(X(17.3), Y(-38), "turning radius", 14, INK, "start")
d.text(X(17.3), Y(-46), "17.8 kpc", 14, INK, "start")
d.line([(X(17.72), Y(-33)), (X(rs), Y(-4))], INK, 1.3, arrow=True)
d.save(__file__)
