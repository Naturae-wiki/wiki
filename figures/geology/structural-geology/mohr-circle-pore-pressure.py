"""Mohr circles for the worked example of the page 'Stress in the crust'
(geology/structural-geology/stress-in-the-crust): total stresses at 3 km depth (sigma_1 = 79.5 MPa
vertical, sigma_3 = 45 MPa) and the same circle shifted left by a hydrostatic pore pressure of
29.4 MPa, with the point for a plane whose normal is 60 degrees from sigma_1. Compression positive."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY

s1, s3, pp = 2700 * 9.81 * 3000 / 1e6, 45.0, 1000 * 9.81 * 3000 / 1e6
d = Diagram(700, 360)
X, Y = 90.0, 30.0  # axis ranges in MPa
f = d.axes(70, 300, 580, 230, [(v / X, str(v)) for v in range(0, 91, 15)],
           [(v / Y, str(v)) for v in (0, 10, 20, 30)],
           xlabel="normal stress σn (MPa, compression positive)", ylabel="shear stress τ (MPa)")
P = lambda a, b: f(a / X, b / Y)
th = math.radians(60)
for shift, col, name in ((0, BLUE, "total"), (pp, RED, "effective")):
    a, b = s1 - shift, s3 - shift
    c, r = (a + b) / 2, (a - b) / 2
    d.line([P(c + r * math.cos(t * math.pi / 60), r * math.sin(t * math.pi / 60)) for t in range(61)], color=col, lw=2,
           dash=None if shift == 0 else "6 4")
    sn, tau = c + r * math.cos(2 * th), r * math.sin(2 * th)
    d.line([P(c, 0), P(sn, tau)], color=col)
    d.node(*P(sn, tau), r=4, fill=col, stroke=col)
    d.text(*P(c, r + 3), f"{name}: σ3 = {b:.1f}, σ1 = {a:.1f}", size=13, color=col)
    d.text(P(sn, tau)[0] + 10, P(sn, tau)[1] + 2, f"({sn:.1f}, {tau:.1f})", size=12, color=col, anchor="start")
ca, ce = (s1 + s3) / 2, (s1 + s3) / 2 - pp
d.line([P(ca, 25.5), P(ce, 25.5)], color=INK, arrow=True)
d.text(*P((ca + ce) / 2, 27.5), f"shift left by pore pressure {pp:.1f} MPa", size=12)
d.save(__file__)
