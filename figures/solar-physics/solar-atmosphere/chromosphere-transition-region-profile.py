"""Left: density against height for an isothermal chromosphere at 6500 K (scale height 158 km), starting
from 2e-4 kg/m3. Right: temperature against height in the transition region for a constant downward
conductive flux of 100 W/m2, T^(7/2) = T0^(7/2) + 7 F z / (2 kappa0), kappa0 = 1e-11 SI, T0 = 1e4 K.
Used by solar-physics/solar-atmosphere/chromosphere-and-transition-region."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE

d = Diagram(760, 380)
H = 1.380649e-23 * 6500 / (1.25 * 1.66054e-27 * 274.2) / 1e3   # km


def rho(z):
    return 2e-4 * math.exp(-z / H)


def v(density):   # axis from 1e-12 to 1e-3
    return (math.log10(density) + 12) / 9


f = d.axes(80, 320, 270, 260, [(k / 3, f"{k * 1000}") for k in range(4)],
           [(1 / 9, "10⁻¹¹"), (4 / 9, "10⁻⁸"), (7 / 9, "10⁻⁵")], "height above the bottom (km)", "density (kg/m³)", 13)
d.line([f(0, v(rho(0))), f(2577 / 3000, v(rho(2577)))], color=BLUE, lw=2.5)
x, y = f(2577 / 3000, v(rho(2577)))
d.node(x, y, r=4, fill=INK)
d.text(x - 10, y + 12, "top", anchor="end")
d.text(185, 125, "one e-fold", color=BLUE, anchor="start")
d.text(185, 143, "every 158 km", color=BLUE, anchor="start")
d.text(215, 18, "Chromosphere", bold=True, size=15)

F, k0, T0 = 100.0, 1e-11, 1e4


def height(T):
    return 2 * k0 * (T**3.5 - T0**3.5) / (7 * F) / 1e3


g = d.axes(450, 320, 270, 260, [(k / 4, f"{k * 250}") for k in range(5)],
           [(k / 4, str(k)) for k in range(5)], "height above the base (km)", "temperature (10⁵ K)", 13)
top = (1000 * 1e3 * 7 * F / (2 * k0) + T0**3.5) ** (1 / 3.5)
Ts = [T0 + (top - T0) * i / 40 for i in range(41)]
d.line([g(height(T) / 1000, T / 4e5) for T in Ts], color=RED, lw=2.5)
for T in (1e5, 2e5):
    x, y = g(height(T) / 1000, T / 4e5)
    d.node(x, y, r=4, fill=INK)
    d.text(x + 14, y + 11, f"{T / 1e3:.0f} 000 K at {height(T):.0f} km", anchor="start")
d.text(585, 18, "Transition region", bold=True, size=15)
d.save(__file__)
