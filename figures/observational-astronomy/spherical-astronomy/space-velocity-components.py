"""Decomposition of a star's space velocity into radial and transverse parts, drawn to scale for the
worked example of Barnard's Star (radial velocity -110 km/s, transverse velocity about 90 km/s), with the
proper motion as the angle swept per year seen from the Sun.
Used by observational-astronomy/spherical-astronomy/proper-motion-and-space-velocity."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY, PALE

mu, d_pc, vr = 10.3, 1.83, -110.0          # arcsec/yr, pc, km/s
vt = 4.74 * mu * d_pc
D = Diagram(640, 410)
sun = (70, 330); star = (420, 150)
D.line([sun, star], color=GREY, lw=1.2, dash="4 3")
D.node(*sun, "", r=9, fill=PALE["ochre"]); D.text(sun[0], sun[1] + 24, "Sun", size=14)
D.node(*star, "", r=6, fill=INK); D.text(star[0] + 12, star[1] + 16, "star", size=14, anchor="start")
L = math.dist(sun, star); ux, uy = (star[0] - sun[0]) / L, (star[1] - sun[1]) / L   # line of sight
px, py = uy, -ux                                                                       # transverse direction
k = 1.3                                                                                 # pixels per km/s
r_end = (star[0] + k * vr * ux, star[1] + k * vr * uy)
t_end = (star[0] + k * vt * px, star[1] + k * vt * py)
v_end = (star[0] + k * (vr * ux + vt * px), star[1] + k * (vr * uy + vt * py))
D.line([star, r_end], color=BLUE, lw=2.5, arrow=True)
D.line([star, t_end], color=RED, lw=2.5, arrow=True)
D.line([star, v_end], color=INK, lw=2.5, arrow=True)
D.line([r_end, v_end], color=GREY, lw=1, dash="3 3"); D.line([t_end, v_end], color=GREY, lw=1, dash="3 3")
D.text(r_end[0] + 14, r_end[1] + 30, f"radial {vr:.0f} km/s", size=13, color=BLUE, anchor="start")
D.text(t_end[0] + 10, t_end[1] - 8, f"transverse {vt:.0f} km/s", size=13, color=RED, anchor="start")
D.text(v_end[0] - 14, v_end[1] - 14, f"space velocity {math.hypot(vr, vt):.0f} km/s", size=13, anchor="end")
D.text(200, 300, "line of sight, d = 1.83 pc", size=13, color=GREY, anchor="start")
D.text(330, 390, "proper motion μ = transverse velocity / distance", size=13, anchor="middle")
D.save(__file__)
