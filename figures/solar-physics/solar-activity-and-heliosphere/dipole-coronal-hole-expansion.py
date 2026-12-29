"""Left: meridional field lines of a solar dipole whose corona is current-free out to a
source surface at 2.5 solar radii (computed from the flux function). Right: the expansion
factor of its open flux tubes against the latitude they reach, with the wind-speed classes
of the empirical relation. Used by the page on coronal holes and the fast and slow solar wind."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

S = 2.5                                   # source surface, solar radii
g = lambda r: (r * r + 2 * S**3 / r)      # sin^2(theta) * g(r) is constant along a field line
sb = math.sqrt(g(S) / g(1))               # sine of the colatitude of the hole's edge

d = Diagram(760, 400)
X, Y, U = 40, 200, 62
P = lambda r, th: (X + U * r * math.sin(th), Y - U * r * math.cos(th))

def trace(psi, r1, sign):
    rs = [1 + (r1 - 1) * (1 - (1 - i / 14)**2) for i in range(15)]  # denser at the top
    pts = [P(r, math.asin(min(1, math.sqrt(psi / g(r))))) for r in rs]
    return pts if sign > 0 else [(x, 2 * Y - y) for x, y in pts]

for sg in (1, -1):
    for lat in (8, 20, 35, 50, 65, 80):
        th = math.radians(90 - lat)
        pts = trace(g(S) * math.sin(th)**2, S, sg)
        rmax = min(3.9, 2.75 / math.cos(th))
        x, y = P(rmax, th)
        end = (x, y if sg > 0 else 2 * Y - y)
        d.line(pts + [end], color=BLUE, lw=1.6)
for top in (1.25, 1.6, 2.1):              # closed loops, both halves
    a = trace(g(top), top, 1)
    b = trace(g(top), top, -1)
    d.line(a + b[::-1][1:], color=RED, lw=1.4, dash="5 3")
arc = [P(S, math.radians(a)) for a in range(0, 181, 5)]
d.line(arc, color=GREY, lw=1.2, dash="2 4")
d.line([(X + U * S, Y), (X + U * 3.9, Y)], color=INK, lw=2.4)
sun = [P(1, math.radians(a)) for a in range(0, 181, 5)]
d.line(sun, lw=1.5)
edge = math.degrees(math.asin(sb))
for sg in (0, 1):                         # the two coronal holes as thick arcs
    d.line([P(0.95, math.radians((a if sg == 0 else 180 - a))) for a in [edge * i / 12 for i in range(13)]], lw=6)
d.line([(X, Y - U * 1), (X, Y + U * 1)], lw=1, color=GREY)
d.text(X + 22, Y, "Sun", 13)
d.text(X + U * 3.2, Y + 14, "current sheet", 12)
d.text(X + 6, 14, "open field lines, solid", 12, anchor="start", color=BLUE)
d.text(X + 6, 388, "closed loops, dashed; holes, thick arcs", 12, anchor="start")

# right panel
x0, y0, w, h = 390, 340, 330, 290
lx = lambda lat: x0 + w * lat / 90
ly = lambda f: y0 - h * math.log10(f) / 2
f0 = (1 + 2 * S**3) / 3 / S**2            # value on the axis
def F(lat):
    st = sb * math.cos(math.radians(lat))    # sine of the colatitude of the footpoint
    b0 = math.hypot(math.sqrt(1 - st * st), st * (S**3 - 1) / (1 + 2 * S**3))   # full surface field, polar = 1
    return f0 * b0 / math.sin(math.radians(lat))
d.axes(x0, y0, w, h, [(a / 90, a) for a in (0, 30, 60, 90)], [(math.log10(v) / 2, v) for v in (1, 4, 11, 30, 100)],
       "", "")
d.text(x0 + w / 2, y0 + 40, "latitude reached at 2.5 solar radii (degrees)", 13)
d.text(x0 - 26, 28, "expansion factor f", 13, anchor="start")
for v in (4, 11, 30):
    d.line([(x0, ly(v)), (x0 + w, ly(v))], color=GREY, lw=1, dash="4 4")
for v, s in ((58, "below 450 km/s"), (18, "450 to 550 km/s"), (6.6, "550 to 650 km/s"), (2.9, "above 650 km/s")):
    d.text(x0 + w - 6, ly(v), s, 12, anchor="end")
lats = [1, 1.5, 2, 3, 4, 6, 8, 11, 15, 20, 26, 34, 44, 56, 70, 90]
d.line([(lx(a), ly(F(a))) for a in lats], color=BLUE, lw=2.4)
d.save(__file__)
