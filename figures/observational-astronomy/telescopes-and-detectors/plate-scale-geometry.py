"""Geometry of plate scale: an objective of aperture D focuses an on-axis star and a star at angle
theta to points separated by s = f theta in the focal plane, f being the focal length; the chief
ray through the centre of the objective is undeviated. Used by
observational-astronomy/telescopes-and-detectors/light-gathering-and-angular-resolution."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(680, 330)
X0, XF, YC, H = 170, 600, 170, 90     # objective x, focal plane x, axis y, half aperture
theta = math.radians(9)
s = (XF - X0) * math.tan(theta)
d.line([(40, YC), (650, YC)], color=GREY, lw=1, dash="4 4")
d.box(X0 - 6, YC - H, 12, 2 * H, fill=PALE["blue"], stroke=BLUE)
d.line([(XF, YC - 120), (XF, YC + 110)], color=INK, lw=2)
for y in (YC - H + 8, YC, YC + H - 8):           # on-axis star: parallel rays to focus on axis
    d.line([(40, y), (X0, y), (XF, YC)], color=BLUE, lw=1.4)
for y in (YC - H + 8, YC, YC + H - 8):           # off-axis star
    x_start = 40
    y_start = y + (X0 - x_start) * math.tan(theta)
    d.line([(x_start, y_start), (X0, y), (XF, YC - s)], color=RED, lw=1.4, dash="6 3")
d.text(X0, YC - H - 18, "objective, aperture D", size=13, color=BLUE)
d.text(XF, YC - 135, "focal plane", size=13)
d.line([(X0, YC + H + 30), (XF, YC + H + 30)], arrow=True)
d.line([(XF, YC + H + 30), (X0, YC + H + 30)], arrow=True)
d.text((X0 + XF) / 2, YC + H + 46, "focal length f", size=13)
d.line([(XF + 18, YC), (XF + 18, YC - s)], arrow=True)
d.line([(XF + 18, YC - s), (XF + 18, YC)], arrow=True)
d.text(XF + 26, YC - s / 2, "s = f θ", size=14, anchor="start")
d.text(X0 + 190, YC - 14, "θ", size=15, color=RED)
d.text(240, YC + H + 12, "star on axis (solid)", size=12, color=BLUE, anchor="start")
d.text(60, 26, "star at angle θ (dashed)", size=12, color=RED, anchor="start")
d.save(__file__)
