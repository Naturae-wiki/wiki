"""The celestial sphere seen in the plane of the observer's meridian, for latitude 38 degrees north:
horizon, zenith, celestial poles at altitude equal to latitude, celestial equator, and the circumpolar
and never-rising caps. Used by observational-astronomy/spherical-astronomy/celestial-sphere."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY, PALE

phi = 38
d = Diagram(640, 420)
cx, cy, R = 320, 215, 150
def pt(alt, r=R):  # alt measured from the north horizon point, counter-clockwise towards the zenith
    a = math.radians(alt)
    return (cx - r * math.cos(a), cy - r * math.sin(a))
circ = [pt(t) for t in range(0, 361, 3)]
d.line(circ, color=INK, lw=1.5)
# circumpolar cap boundary and never-rise boundary: small circles of declination +-(90-phi), seen edge-on
for sgn, col, lab in ((1, GREEN, "always above horizon"), (-1, RED, "never rises")):
    p0 = 180 - phi if sgn > 0 else -phi  # direction of pole in this parametrisation
    pole = phi if sgn > 0 else phi + 180
    a1, a2 = pole - phi, pole + phi
    d.line([pt(a1), pt(a2)], color=col, lw=1.5, dash="6 4")
d.line([pt(0), pt(180)], color=INK, lw=2)                 # horizon
d.line([pt(phi + 180), pt(phi)], color=BLUE, lw=1.5)      # polar axis
d.line([pt(phi - 90), pt(phi + 90)], color=BLUE, lw=1.5, dash="2 3")  # celestial equator
d.line([pt(90), pt(270)], color=GREY, lw=1, dash="3 3")   # zenith-nadir
d.node(cx, cy, "", r=4, fill=INK)
for alt, lab, dx, dy, anc in ((90, "zenith", 0, -16, "middle"), (270, "nadir", 0, 18, "middle"),
                               (0, "N", -14, 0, "end"), (180, "S", 14, 0, "start"),
                               (phi, "north celestial pole", -10, -10, "end"),
                               (phi + 180, "south celestial pole", 10, 10, "start"),
                               (phi + 90, "celestial equator", 10, -12, "start")):
    x, y = pt(alt)
    d.node(x, y, "", r=3.5, fill=INK)
    d.text(x + dx, y + dy, lab, size=13, anchor=anc)
# altitude arc of the pole
arc = [pt(t, 55) for t in range(0, int(phi) + 1, 3)] + [pt(phi, 55)]
d.line(arc, color=BLUE, lw=1.5)
x, y = pt(phi / 2, 78); d.text(x, y, "38°", size=13, color=BLUE)
x, y = pt(phi + 45, 40); d.text(x, y, "90°", size=12, color=BLUE)
d.text(cx + 14, cy - 12, "observer", size=12, anchor="start")
d.text(cx - 175, cy + 14, "horizon", size=13, anchor="start")
x, y = pt(phi - 25, R + 6); d.text(x - 6, y - 4, "circumpolar cap", size=13, color=GREEN, anchor="end")
x, y = pt(phi + 160, R + 6); d.text(x + 6, y + 18, "never-rising cap", size=13, color=RED, anchor="start")
d.text(320, 405, "Meridian plane, latitude 38° N: the pole stands as high as the latitude.", size=13)
d.save(__file__)
