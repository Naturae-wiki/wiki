"""Why ions form crystals, and why the crystals are brittle.

Left: a layer of the rock-salt structure with ion radii to scale (sodium 102 pm, chloride 181 pm),
before and after the upper half is moved sideways by one ion distance. Right: electrostatic energy
released per mole of ion pairs at a fixed distance of 283 pm, for a pair, a chain, a square sheet and
the rock-salt crystal; the lattice sums are computed here (Evjen's method).
Used by general-chemistry/chemical-bonding/ionic-bonding.
"""
import sys
from itertools import product
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

K = 138935.458  # e^2 N_A / (4 pi eps0) in kJ pm / mol
R0 = 283        # pm


def madelung(dim, n=20):
    """Alternating lattice sum over a cube of half-side n, ions on the surface counted by halves."""
    s = 0
    for p in product(range(-n, n + 1), repeat=dim):
        r2 = sum(c * c for c in p)
        if r2:
            w = 0.5 ** sum(abs(c) == n for c in p)
            s -= w * (-1) ** (sum(p) % 2) / r2 ** 0.5
    return s


fig = Svg(660, 380)
A, RC, RA = 33, 33 * 102 / 283, 33 * 181 / 283


def layer(x0, y0, shift):
    for j in range(4):
        dx = shift * A if j < 2 else 0
        for i in range(6):
            x, y = x0 + i * A + dx, y0 + j * A
            if (i + j) % 2:
                fig.circle(x, y, RA, "#dfe8ee", BLUE, 1.3)
                fig.text(x, y + 5, "−", 15, BLUE)
            else:
                fig.circle(x, y, RC, "#f0dcd7", RED, 1.3)
                fig.text(x, y + 5, "+", 15, RED)


fig.text(150, 24, "Crystal layer: opposite ions face each other", 13, weight="bold")
layer(50, 60, 0)
fig.text(150, 212, "Shifted by one ion: like ions face each other", 13, weight="bold")
layer(50, 248, 1)
for y in (60 + 1.5 * A, 248 + 1.5 * A):
    fig.line(18, y, 282, y, INK, 1, "5 4")
fig.arrow(8, 264, 40, 264)

x0, base, h = 372, 322, 0.285
fig.text(500, 24, "Energy released (kJ/mol of ion pairs)", 13, weight="bold")
fig.line(x0 - 12, base, 650, base, INK, 1.4)
for k, (name, m) in enumerate((("pair", 1.0), ("chain", madelung(1, 2000)), ("sheet", madelung(2, 60)), ("crystal", madelung(3)))):
    e = m * K / R0
    x = x0 + k * 70
    fig.rect(x, base - h * e, 48, h * e, "#e6ecdc", INK, 1.2)
    fig.text(x + 24, base - h * e - 8, f"{e:.0f}", 14)
    fig.text(x + 24, base + 18, name, 13)
    fig.text(x + 24, base + 36, f"× {m:.3f}", 13)
    print(name, m, e)
fig.save(__file__)
