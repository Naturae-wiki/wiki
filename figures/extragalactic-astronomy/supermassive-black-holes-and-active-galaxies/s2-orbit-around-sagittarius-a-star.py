"""Orbits of three stars around Sagittarius A*, computed from the published orbital elements.

Elements (semi-major axis in arcseconds, eccentricity, inclination, node, pericentre angle, time of pericentre)
and mass 4.297e6 solar masses at 8277 pc: GRAVITY Collaboration 2022, table of the four-star fit.
Left: orbits of S2, S38 and S55 on the sky, with dots for S2 every year. Right: line-of-sight velocity of S2
(Keplerian, positive when receding) against time.
Used by content/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/sagittarius-a-star.md.
"""
import sys
from math import cos, pi, radians, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE

R0, MASS = 8277, 4.297e6                      # pc, solar masses
AU_PER_YR = 4.74047                           # km/s
STARS = {"S2": (0.12495, 0.88441, 134.70, 228.19, 66.25, 2018.3789),
         "S38": (0.14254, 0.8145, 166.65, 109.45, 27.17, 2022.7044),
         "S55": (0.10440, 0.7267, 158.52, 314.94, 322.78, 2021.6940)}


def on_sky(name, ecc):
    """Offsets north and east (arcsec) and line-of-sight velocity (km/s) at eccentric anomaly ecc."""
    a, e, inc, node, om, _ = STARS[name]
    i, O, w = radians(inc), radians(node), radians(om)
    x, y = a * (cos(ecc) - e), a * sqrt(1 - e * e) * sin(ecc)
    north = x * (cos(O) * cos(w) - sin(O) * sin(w) * cos(i)) + y * (-cos(O) * sin(w) - sin(O) * cos(w) * cos(i))
    east = x * (sin(O) * cos(w) + cos(O) * sin(w) * cos(i)) + y * (-sin(O) * sin(w) + cos(O) * cos(w) * cos(i))
    au = a * R0
    rate = 2 * pi / sqrt(au ** 3 / MASS) / (1 - e * cos(ecc))
    vx, vy = -au * sin(ecc) * rate, au * sqrt(1 - e * e) * cos(ecc) * rate
    return north, east, sin(i) * (vx * sin(w) + vy * cos(w)) * AU_PER_YR


def anomaly(name, t):
    a, e, *_, tp = STARS[name]
    m = 2 * pi * (t - tp) / sqrt((a * R0) ** 3 / MASS)
    m = (m + pi) % (2 * pi) - pi
    lo, hi = -pi, pi
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid - e * sin(mid) < m else (lo, mid)
    return lo


d = Diagram(740, 390)
S = 800                                       # pixels per arcsecond


def px(north, east):
    return 130 - S * east, 212 - S * north


for name, col, dash, lw in (("S2", RED, None, 2.2), ("S38", BLUE, "7 4", 1.6), ("S55", OCHRE, "2 3", 1.8)):
    d.line([px(*on_sky(name, 2 * pi * k / 120)[:2]) for k in range(121)], color=col, dash=dash, lw=lw)
for y in range(2003, 2019):
    X, Y = px(*on_sky("S2", anomaly("S2", y))[:2])
    d.shapes.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="3" fill="{RED}"/>')
X, Y = px(0, 0)
d.lines.append(f'<path d="M{X - 7:.0f} {Y:.0f}h14M{X:.0f} {Y - 7:.0f}v14" stroke="{INK}" stroke-width="2.5"/>')
d.text(228, 95, "S2", color=RED, bold=True)
d.text(330, 180, "S38", color=BLUE, bold=True)
d.text(48, 318, "S55", color=OCHRE, bold=True)
d.text(12, 58, "Sagittarius A*", size=13, anchor="start")
d.line([(62, 68), (125, 203)], lw=0.8)
d.line([(215, 350), (215 + 0.1 * S, 350)], lw=2)
d.text(255, 368, "0.1 arcsec = 828 AU", size=13)
d.text(20, 20, "On the sky (north up, east left)", anchor="start")
T0, T1, V0, V1 = 2003, 2020, -2500, 4500
f = d.axes(450, 330, 275, 290, [((t - T0) / (T1 - T0), str(t)) for t in (2005, 2010, 2015, 2020)],
           [((v - V0) / (V1 - V0), str(v).replace("-", "\u2212")) for v in (-2000, 0, 2000, 4000)])
d.text(410, 20, "Line-of-sight velocity of S2 (km/s)", anchor="start")
d.text(587, 366, "year")
ts = [T0 + 0.25 * k for k in range(60)] + [2017.9 + 0.01 * k for k in range(100)] + [2018.9 + 0.1 * k for k in range(12)]
pts = [(t, on_sky("S2", anomaly("S2", t))[2]) for t in ts]
d.line([f((t - T0) / (T1 - T0), (v - V0) / (V1 - V0)) for t, v in pts], color=RED, lw=2)
d.line([f(0, -V0 / (V1 - V0)), f(1, -V0 / (V1 - V0))], lw=0.8, dash="3 3")
tp = STARS["S2"][5]
d.line([f((tp - T0) / (T1 - T0), 0), f((tp - T0) / (T1 - T0), 0.98)], lw=0.8, dash="6 4")
d.text(*f(0.40, 0.9), "closest approach,", size=13)
d.text(*f(0.40, 0.845), "May 2018 (dashed)", size=13)
v = [w for _, w in pts]
print("velocity range %.0f to %.0f km/s" % (min(v), max(v)))
d.save(__file__)
