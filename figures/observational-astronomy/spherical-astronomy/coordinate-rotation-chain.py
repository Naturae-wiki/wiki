"""Chain of rotations linking the celestial coordinate systems: ecliptic, equatorial, hour-angle
and horizontal frames, and the galactic frame, with the rotation (axis and angle) that takes
components from one frame to the next. Used by
content/observational-astronomy/spherical-astronomy/coordinate-transformations-on-the-sky.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, RED, PALE

d = Diagram(720, 300)
W, H = 150, 64
boxes = {"ecl": (20, 40, "ecliptic\n(λ, β)"), "eq": (285, 40, "equatorial\n(α, δ)"),
         "ha": (285, 200, "hour angle\n(H, δ)"), "hor": (550, 200, "horizontal\n(A, a)"),
         "gal": (550, 40, "galactic\n(l, b)")}
for k, (x, y, lab) in boxes.items():
    d.box(x, y, W, H, lab, fill=PALE["blue"] if k in ("eq", "ha") else PALE["grey"], r=6)
d.line([(170, 72), (285, 72)], arrow=True)
d.text(228, 56, "R_x(ε)", size=13, color=RED)
d.line([(435, 72), (550, 72)], arrow=True)
d.text(492, 56, "3 fixed angles", size=13, color=RED)
d.text(492, 92, "(set by the NGP)", size=12)
d.line([(360, 104), (360, 200)], arrow=True)
d.text(372, 140, "H = LST − α", size=13, color=RED, anchor="start")
d.text(372, 160, "(reflection + R_z)", size=12, anchor="start")
d.line([(435, 232), (550, 232)], arrow=True)
d.text(492, 216, "tilt by 90° − φ", size=13, color=RED)
d.text(492, 252, "+ axis relabel", size=12)
d.text(95, 150, "top row: fixed on the sky", size=13, color=BLUE)
d.text(95, 170, "(slowly precessing)", size=12, color=BLUE)
d.text(625, 290, "depends on place and time", size=12, color=BLUE)
d.save(__file__)
