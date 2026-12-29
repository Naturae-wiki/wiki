"""Left: equatorial plane out to 1.4 au with a 90 degree sector of 750 km/s wind between
400 km/s wind; the kinematic overlap ahead of the fast stream is the interaction region, the
gap behind it the rarefaction. Right: meridional cut of the heliospheric current sheet for a
dipole tilted by 20 degrees in a 400 km/s wind. Used by the page on the Parker spiral and
heliospheric current sheet."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

AU, OM = 1.495979e11, 2 * math.pi / (25.38 * 86400)
SLOW, FAST = OM * AU / 4.0e5, OM * AU / 7.5e5      # radians of lag per au

d = Diagram(780, 400)
X, Y, U = 185, 205, 115
def pt(r, phi):
    return X + U * r * math.cos(phi), Y - U * r * math.sin(phi)
def spiral(phi0, k, rmax=1.4, n=16):
    return [pt(rmax * i / n, phi0 - k * rmax * i / n) for i in range(n + 1)]
def fill(pts, color):
    d.lines.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f' Z" fill="{color}"/>')
def rim(a, b, r=1.4, n=8):
    return [pt(r, a + (b - a) * i / n) for i in range(n + 1)]

lead, trail = math.radians(215), math.radians(125)
# overlap: slow parcels sent before the edge are met by fast ones; gap behind the trailing edge
for edge, col in ((lead, PALE["ochre"]), (trail, PALE["grey"])):
    a, b = spiral(edge, SLOW), spiral(edge, FAST)
    fill(a + rim(edge - SLOW * 1.4, edge - FAST * 1.4)[1:-1] + b[::-1], col)
for deg in (245, 275, 305, 335, 5, 35, 65, 95):
    d.line(spiral(math.radians(deg), SLOW), color=BLUE, lw=1.2, dash="5 3")
for deg in (140, 158, 176, 194):
    d.line(spiral(math.radians(deg), FAST), color=RED, lw=1.8)
d.line([pt(1, math.radians(a)) for a in range(0, 361, 8)], color=GREY, lw=1, dash="2 3")
d.node(X, Y, r=5, fill=INK)
d.line([pt(0.17, math.radians(a)) for a in range(-40, 100, 20)], arrow=True, lw=1.3)
d.text(8, 62, "compressed", 13, bold=True, anchor="start")
d.line([(46, 72), (58, 112)], lw=1)
d.text(*pt(1.24, math.radians(64)), "rarefied", 13, bold=True)
d.text(8, 14, "Seen from above the north pole", 13, anchor="start")
d.text(8, 388, "solid: 750 km/s; dashed: 400 km/s; dotted: 1 au", 12, anchor="start")

# right: current sheet
x0, y0, u = 420, 205, 27.5
tilt = math.tan(math.radians(20))
for top, sgn in ((1, 1), (-1, -1)):
    e = math.radians(20)
    d.line([(x0, y0), (x0 + 12 * u * math.cos(e), y0 - sgn * 12 * u * math.sin(e))], color=GREY, lw=1, dash="4 4")
pts = []
for i in range(0, 97):
    r = 12 * i / 96
    lam = math.atan(tilt * math.sin(SLOW * r))
    pts.append((x0 + u * r * math.cos(lam), y0 - u * r * math.sin(lam)))
d.line(pts, color=INK, lw=2.6)
d.node(x0, y0, r=5, fill=INK)
d.line([(x0, 372), (x0 + 12 * u, 372)])
for v in (0, 3, 6, 9, 12):
    d.line([(x0 + u * v, 372), (x0 + u * v, 377)])
    d.text(x0 + u * v, 387, v, 12)
d.text(x0 + 6 * u, 358, "distance from the Sun (au)", 12)
d.text(x0, 14, "Cut through the rotation axis", 13, anchor="start")
d.line([(x0, y0 - 14), (x0, 40)], color=GREY, lw=1, arrow=True)
d.text(x0 + 8, 44, "north", 12, anchor="start")
d.text(x0 + 5.2 * u, 80, "field away from the Sun", 13, color=RED)
d.text(x0 + 5.2 * u, 330, "field towards the Sun", 13, color=BLUE)
d.save(__file__)
