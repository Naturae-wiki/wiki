"""Scale map of the Local Group in the plane through the Milky Way, Andromeda and Triangulum.
Distances from the Galactocentric vectors in Patel et al. (2025); the dashed circle is the turnaround
radius for 2.3e12 solar masses, computed as in the text. Used by the page local-group."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

A = (-382.5, 617.6, -284.4)   # M31, kpc
B = (-515.4, 531.3, -445.3)   # M33, kpc
norm = lambda v: math.sqrt(sum(c * c for c in v))
ra, rb = norm(A), norm(B)
ang = math.acos(sum(p * q for p, q in zip(A, B)) / ra / rb)
m31, m33 = (ra, 0.0), (rb * math.cos(ang), rb * math.sin(ang))
# barycentre with halo masses 1.15 (Milky Way + LMC), 1.3 and 0.3 (units of 1e12 solar masses)
m = (1.15, 1.3, 0.3)
cx = (m[1] * m31[0] + m[2] * m33[0]) / sum(m)
cy = m[2] * m33[1] / sum(m)
R = (8 * 4.4985e-6 * 2.3e12 * 13.8**2 / math.pi**2) ** (1 / 3)

s = 0.2                       # pixels per kpc
d = Diagram(640, 500)
P = lambda x, y: (320 + (x - cx) * s, 250 - (y - cy) * s)
d.shapes.append(f'<circle cx="320" cy="250" r="{R * s:.1f}" fill="none" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="6 5"/>')
o, a, b = P(0, 0), P(*m31), P(*m33)
d.line([o, a], GREY, 1.2); d.line([o, b], GREY, 1.2); d.line([a, b], GREY, 1.2)
d.node(*o, r=round(50 * s), fill="none", stroke=GREEN, lw=1.5)
d.node(*o, r=5, fill=BLUE, stroke=BLUE)
d.node(*a, r=6, fill=RED, stroke=RED)
d.node(*b, r=4, fill=OCHRE, stroke=OCHRE)
d.line([(315, 250), (325, 250)], INK, 1.5); d.line([(320, 245), (320, 255)], INK, 1.5)
d.text(o[0], o[1] + 26, "Milky Way", 14, BLUE, bold=True)
d.text(o[0], o[1] - 50, "ring: distance", 12, GREEN)
d.text(o[0], o[1] - 36, "of the LMC,", 12, GREEN)
d.text(o[0], o[1] - 22, "50 kpc", 12, GREEN)
d.text(a[0] + 12, a[1] + 14, "Andromeda", 14, RED, "start", bold=True)
d.text(b[0] + 10, b[1] - 8, "Triangulum", 14, OCHRE, "start", bold=True)
d.text((o[0] + a[0]) / 2 + 26, a[1] + 14, "780 kpc", 13)
d.text((o[0] + b[0]) / 2 - 6, (o[1] + b[1]) / 2 - 16, "864 kpc", 13)
d.text((a[0] + b[0]) / 2 + 12, (a[1] + b[1]) / 2 + 2, "226 kpc", 13, anchor="start")
d.text(320, 285, "+ centre of mass", 12)
d.text(320, 60, "inside: falling back", 13, GREY, italic=True)
d.text(320, 440, "turnaround radius, about 1.2 Mpc", 13, GREY, italic=True)
d.line([(30, 480), (30 + 500 * s, 480)], INK, 2)
d.text(30 + 250 * s, 466, "500 kpc", 13)
d.save(__file__)
