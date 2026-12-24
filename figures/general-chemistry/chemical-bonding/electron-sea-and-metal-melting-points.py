"""The electron-sea picture of a metal and the melting points of the metals of periods 4 and 6.

Left: schematic layer of positive ion cores in the shared valence electrons (small dots, one per core,
as in an alkali metal), before and after the upper half is moved by one atom. Right: melting points
in kelvin against group number, data from the Python package mendeleev 1.4.
Used by general-chemistry/chemical-bonding/metallic-bonding.
"""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

P4 = [("K", 337), ("Ca", 1115), ("Sc", 1814), ("Ti", 1943), ("V", 2183), ("Cr", 2180), ("Mn", 1519), ("Fe", 1811),
      ("Co", 1768), ("Ni", 1728), ("Cu", 1358), ("Zn", 693), ("Ga", 303)]
P6 = [("Cs", 302), ("Ba", 1000), ("Lu", 1936), ("Hf", 2506), ("Ta", 3290), ("W", 3687), ("Re", 3458), ("Os", 3306),
      ("Ir", 2719), ("Pt", 2041), ("Au", 1337), ("Hg", 234), ("Tl", 577)]

fig = Svg(660, 380)
random.seed(4)
A = 36


def dots(points, size, color):
    d = "".join(f"M{x:.0f} {y:.0f}h0" for x, y in points)
    fig.raw(f'<path d="{d}" stroke="{color}" stroke-width="{size}" stroke-linecap="round"/>')


def layer(x0, y0, shift):
    cores, electrons = [], []
    for j in range(4):
        dx = shift * A if j < 2 else 0
        if j % 2 == 0:
            fig.rect(x0 - 20 + dx, y0 - A / 2 + j * A, 5 * A + 22, 2 * A, "#dfe8ee", "none")
        for i in range(5):
            x, y = x0 + i * A + dx, y0 + j * A
            cores.append((x, y))
            electrons.append((x + A / 2 + random.uniform(-2, 2), y + random.uniform(-13, 13)))
    dots(cores, 23, RED)
    dots(cores, 20, "#f0dcd7")
    d = "".join(f"M{x - 4:.0f} {y:.0f}h8m-4 -4v8" for x, y in cores)
    fig.raw(f'<path d="{d}" stroke="{RED}" stroke-width="1.4"/>')
    dots(electrons, 4.6, BLUE)


fig.text(134, 20, "Cores in shared electrons", 13, weight="bold")
layer(48, 54, 0)
fig.text(134, 206, "Shifted by one atom: same surroundings", 13, weight="bold")
layer(48, 242, 1)
for y in (54 + 1.5 * A, 242 + 1.5 * A):
    fig.line(14, y, 262, y, INK, 1, "5 4")
fig.arrow(16, 260, 50, 260)


def x(g):
    return 334 + (g - 1) * 25.5


def y(t):
    return 328 - t * 0.074


for t in range(0, 4001, 1000):
    fig.line(322, y(t), 650, y(t), "#ddd6ca", 0.8)
    fig.text(317, y(t) + 4.5, str(t), 13, anchor="end")
fig.line(322, y(0), 650, y(0), INK, 1.4)
for g in range(1, 14):
    fig.text(x(g), 345, str(g), 13)
fig.text(x(7), 365, "Group number", 13)
fig.text(480, 20, "Melting point (K)", 13, weight="bold")
for data, color, dash, lab in ((P4, BLUE, "6 4", {"K": (-2, -9), "V": (-3, -9), "Mn": (0, 18), "Cu": (-7, 16),
                                                  "Zn": (10, -6), "Ga": (6, 17), "Fe": (3, 18)}),
                               (P6, RED, None, {"Cs": (13, 14), "W": (0, -9), "Hf": (-14, 0), "Ir": (14, -2), "Au": (12, -5),
                                                "Hg": (-13, 6), "Tl": (6, -9)})):
    fig.path([(x(i + 1), y(t)) for i, (_, t) in enumerate(data)], color, 1.8, dash)
    for i, (s, t) in enumerate(data):
        fig.circle(x(i + 1), y(t), 3, "#fbf8f2" if dash else color, color)
        if s in lab:
            fig.text(x(i + 1) + lab[s][0], y(t) + lab[s][1], s, 13, color)
fig.text(x(9.6), y(3480), "period 6", 13, RED, anchor="start")
fig.text(x(6.4), y(880), "period 4 (dashed)", 13, BLUE)
fig.save(__file__)
