"""Kippenhahn-Schlueter sheet: exact field lines z = 2H ln cosh(x/w) sagging under the prominence, and the
profiles of pressure and vertical field across it. Numbers are those of the worked example
(T = 10^4 K, central pressure 0.01 Pa, horizontal field 1 mT).
Used by content/solar-physics/solar-magnetism/prominences-and-filaments.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import math
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

H = 1.380649e-23 * 1e4 / (1.67262e-27 * 274) / 1e6      # scale height, Mm
BX = 1e-3
BI = math.sqrt(2 * 4e-7 * math.pi * 0.01)
W = 2 * H * BX / BI                                      # half-width, Mm
d = Diagram(720, 360)

# left: field lines, x from -12 to 12 Mm, heights stretched
cx, base, sx, sz = 180, 300, 12.0, 24.0
for i in range(-12, 13):                                 # sheet, grey level follows sech^2
    a = 1 / math.cosh(i * .5 / W) ** 2
    c = round(255 - 95 * a)
    d.box(cx + i * .5 * sx - 3.1, 70, 6.2, 232, fill=f"rgb({c},{c-3},{c-8})", stroke="none", lw=0)
d.lines, d.shapes = d.shapes, []                         # the sheet goes under the lines
for k in range(5):
    pts = [(cx + x * .5 * sx, base - 12 - k * 45 - sz * 2 * H * math.log(math.cosh(x * .5 / W)))
           for x in range(-24, 25, 2)]
    d.line(pts, color=BLUE, lw=2)
    d._head(pts[-1][0] + 4, pts[-1][1] - 3, math.radians(-22), BLUE, size=10)
d.text(cx, 20, "Dipped field lines and dense sheet", bold=True)
d.text(cx, 42, "heights stretched 2 times", size=12)
d.line([(cx, 122), (cx, 160)], color=INK, lw=2.5, arrow=True)
d.text(cx + 8, 130, "weight", size=13, anchor="start")
d.line([(cx, 226), (cx, 188)], color=RED, lw=2.5, arrow=True)
d.text(cx + 8, 212, "tension", size=13, anchor="start", color=RED)
d.line([(cx - 5 * sx, 322), (cx + 5 * sx, 322)], lw=1.5)
for s in (-5, 5):
    d.line([(cx + s * sx, 317), (cx + s * sx, 327)])
d.text(cx, 340, "10 Mm", size=13)

# right: profiles
f = d.axes(420, 290, 260, 210, [(0, "-12"), (.25, "-6"), (.5, "0"), (.75, "6"), (1, "12")],
           [(0, "-1"), (.5, "0"), (1, "1")], "distance across the sheet (Mm)")
d.line([f(0, .5), f(1, .5)], color=GREY, lw=1, dash="3 3")
X = [i * .6 - 12 for i in range(41)]
d.line([f((x + 12) / 24, .5 + .5 * math.tanh(x / W)) for x in X], color=BLUE, lw=2.2, dash="8 4")
d.line([f((x + 12) / 24, .5 + .5 / math.cosh(x / W) ** 2) for x in X], color=RED, lw=2.2)
d.text(550, 20, "Profiles, relative to their maxima", bold=True)
d.text(504, 104, "pressure", size=13, color=RED, anchor="end")
d.text(612, 128, "vertical field", size=13, color=BLUE, anchor="start")
d.save(__file__)
