"""Left: solubility of group 2 hydroxides (4 s^3 = Ksp) and sulfates (s^2 = Ksp) at 25 °C, ideal solutions.
Right: electrostatic lattice energy gained when MCO3 becomes MO, 4 M k (1/(r+140) - 1/(r+180)).

Data: Ksp from Chemistry 2e (module m68868; BaSO4 from the Gibbs energies of module m68865); radii of M2+ (six
neighbours) in pm; M = 1.748 (rock salt), k = 1.389e5 kJ pm/mol; 180 pm is an assumed effective radius of carbonate.
Used by inorganic-chemistry/main-group-elements/alkaline-earth-metals.
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

METALS = ["Mg", "Ca", "Sr", "Ba"]
OH = [(k / 4) ** (1 / 3) for k in (8.9e-12, 1.3e-6, 3.2e-4, 5.0e-3)]
SO4 = [k ** 0.5 for k in (6.1e-5, 3.2e-7, 1.03e-10)]
R = [72, 100, 118, 135]
GAIN = [4 * 1.748 * 1.389e5 * (1 / (r + 140) - 1 / (r + 180)) for r in R]

fig = Svg(660, 380)
fig.text(195, 22, "Solubility s / (mol/L)", 14, weight="bold")


def x(i):
    return 95 + i * 78


def y(s):
    return 50 - (log10(s)) * 52


for e in range(0, -6, -1):
    fig.line(62, y(10 ** e), 350, y(10 ** e), "#ddd6ca", 0.8)
    fig.text(56, y(10 ** e) + 4.5, "1" if e == 0 else f"10^{{−{-e}}}", 13, anchor="end")
fig.path([(x(i), y(v)) for i, v in enumerate(OH)], BLUE, 2.3)
fig.path([(x(i + 1), y(v)) for i, v in enumerate(SO4)], RED, 2.3, "8 5")
for i, v in enumerate(OH):
    fig.circle(x(i), y(v), 4.2, fill=BLUE, stroke=BLUE)
for i, v in enumerate(SO4):
    fig.rect(x(i + 1) - 4, y(v) - 4, 8, 8, fill=RED, stroke=RED)
fig.text(248, y(0.2), "hydroxides M(OH)_2", 13, BLUE)
fig.text(180, y(1.1e-4) + 25, "sulfates MSO_4", 13, RED)
for i, k in enumerate(METALS):
    fig.text(x(i), 345, k, 15, weight="bold")
fig.text(205, 370, "MgSO_4 is off the scale: very soluble", 13)

fig.line(372, 20, 372, 365, "#c9c0b3", 1)
fig.text(520, 22, "MCO_3 → MO: lattice gain", 14, weight="bold")
fig.text(520, 42, "electrostatic model, kJ/mol", 13)
for i, (k, g) in enumerate(zip(METALS, GAIN)):
    px, h = 392 + i * 66, g * 0.33
    fig.rect(px, 322 - h, 48, h, fill="#e3e6d6", stroke=INK)
    fig.text(px + 24, 314 - h, f"{g:.0f}", 13)
    fig.text(px + 24, 345, k, 15, weight="bold")
fig.line(384, 322, 652, 322, INK, 1.4)
fig.text(520, 370, "less gain = harder to decompose", 13)
fig.save(__file__)
