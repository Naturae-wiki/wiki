"""Left: Parker spiral field lines (400 km/s wind) seen from the north, with a CME-driven shock
crossing the line that leads to Earth. Right: onset time of protons that travel 1.17 au along that
line without scattering, against 1/beta. Both are computed.
Used by content/solar-physics/solar-activity-and-heliosphere/solar-energetic-particles.md"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(760, 420)
AU, C = 1.496e11, 2.998e8
X = 2.865e-6 * AU / 4e5               # winding angle of the spiral at 1 au, rad (25.4 day rotation)
PATH = 0.5 * (math.sqrt(1 + X * X) + math.asinh(X) / X)     # au

# (a) geometry
cx, cy, s = 180, 225, 150             # Sun, pixels per au
P = lambda r, a: (cx + s * r * math.cos(a), cy - s * r * math.sin(a))
d.text(180, 16, "(a) seen from the north", bold=True)
d.line([P(1, math.radians(k)) for k in range(0, 361, 6)], color=GREY, lw=1, dash="2 4")
for k in range(6):
    a0 = k * math.pi / 3
    pts = [P(r / 20, a0 + X * (1 - r / 20)) for r in range(1, 21)]
    d.line(pts, color=BLUE if k == 0 else GREY, lw=3 if k == 0 else 1.2)
nose = math.radians(40)
d.line([P(0.42 * (1 - 0.25 * (t / 60) ** 2), nose + math.radians(t)) for t in range(-60, 61, 6)], color=RED, lw=5)
hit = P(0.41, X * 0.59)
d.node(hit[0], hit[1], r=5, fill=RED, stroke=INK, lw=1)
d.node(cx, cy, r=11, fill=OCHRE, stroke=INK)
d.node(*P(1, 0), r=7, fill=BLUE, stroke=INK)
d.text(P(1, 0)[0] + 12, cy + 18, "Earth", anchor="start", bold=True)
d.text(cx - 32, cy, "Sun", bold=True)
d.text(234, 160, "shock", color=RED, bold=True, anchor="start")
d.text(180, 398, "solar west is up, rotation anticlockwise", size=13)

# (b) velocity dispersion
f = d.axes(450, 350, 285, 280, [(k / 8, k) for k in range(0, 9, 2)], [(k / 80, k) for k in range(0, 81, 20)],
           "", "")
beta = lambda E: math.sqrt(1 - 1 / (1 + E / 938.27) ** 2)
slope = PATH * AU / C / 60
d.text(592, 16, "(b) first arrival of protons", bold=True)
d.text(592, 392, "1/β = c / speed", size=13)
d.text(395, 48, "minutes after release", size=13, anchor="start")
d.line([f(0, 0), f(1, 8 * slope / 80)], color=BLUE, lw=1.5, dash="6 4")
for E, name in ((1000, "1 GeV"), (100, "100 MeV"), (30, "30 MeV"), (10, "10 MeV")):
    x, y = f(1 / beta(E) / 8, slope / beta(E) / 80)
    d.node(x, y, r=5, fill=RED, stroke=INK, lw=1)
    d.text(x + 10, y + 12, name, size=13, anchor="start") if E != 10 else d.text(x - 10, y - 12, name, size=13, anchor="end")
d.text(f(.42, .13)[0], f(.42, .13)[1], "slope = path length / c", size=13, anchor="start", color=BLUE)
d.save(__file__)
