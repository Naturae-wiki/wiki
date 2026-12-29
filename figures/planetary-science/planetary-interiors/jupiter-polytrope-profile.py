"""Density and pressure inside Jupiter modelled as an n = 1 polytrope.

Density rho = rho_c sin(pi x)/(pi x) and pressure P = K rho^2 against fractional radius x,
with Jupiter's mass (318 Earth masses) and radius (70 000 km). Used by
content/planetary-science/planetary-interiors/interiors-of-giant-planets.md.
"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY

G, M, R = 6.674e-11, 318 * 5.97e24, 7.0e7
rho_c = math.pi * M / (4 * R**3)          # kg/m^3
P_c = math.pi * G * M**2 / (8 * R**4)     # Pa
rho_mean = 3 * M / (4 * math.pi * R**3)

d = Diagram(640, 380)
x0, y0, w, h = 80, 320, 480, 250
ax = d.axes(x0, y0, w, h, [(u / 5, f"{u / 5:.1f}") for u in range(6)],
            [(v / 5, f"{v:.0f}") for v in range(6)], xlabel="fractional radius r/R",
            ylabel="density (g/cm³), solid")
xs = [i / 40 for i in range(41)]
dens = [rho_c * (1 if x == 0 else math.sin(math.pi * x) / (math.pi * x)) / 1000 for x in xs]
d.line([ax(x, r / 5) for x, r in zip(xs, dens)], color=RED, lw=2.5)
# pressure on a right-hand scale, 0 to 50 Mbar
pres = [P_c * (r * 1000 / rho_c) ** 2 / 1e11 for r in dens]
d.line([ax(x, p / 50) for x, p in zip(xs, pres)], color=BLUE, lw=2, dash="7 4")
d.line([(x0 + w, y0), (x0 + w, y0 - h)])
for v in range(6):
    d.line([(x0 + w, y0 - v / 5 * h), (x0 + w + 5, y0 - v / 5 * h)])
    d.text(x0 + w + 10, y0 - v / 5 * h, f"{v * 10}", size=12, anchor="start")
d.text(x0 + w, y0 - h - 14, "pressure (Mbar), dashed", size=13, anchor="end")
d.line([ax(0, rho_mean / 1000 / 5), ax(1, rho_mean / 1000 / 5)], color=GREY, lw=1, dash="2 3")
d.text(*ax(0.97, rho_mean / 1000 / 5 + 0.05), f"mean {rho_mean / 1000:.2f} g/cm³", size=12, color=GREY, anchor="end")
d.text(*ax(0.13, rho_c / 1000 / 5 + 0.06), f"centre {rho_c / 1000:.2f} g/cm³", size=12, color=RED, anchor="start")
d.text(*ax(0.02, P_c / 1e11 / 50 - 0.2), f"centre {P_c / 1e11:.0f} Mbar", size=12, color=BLUE, anchor="start")
d.save(__file__)
