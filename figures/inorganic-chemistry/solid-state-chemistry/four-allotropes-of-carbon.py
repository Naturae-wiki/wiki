"""Diamond (cubic cell), graphite (two layers), buckminsterfullerene and a (6,6) nanotube, projected from
computed coordinates; thick lines are in front, thin ones behind.
Used by content/inorganic-chemistry/solid-state-chemistry/allotropes-of-carbon.md"""
import sys
from itertools import product
from math import cos, dist, pi, radians, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 480)


def bonds(atoms, d):
    return [(p, q) for i, p in enumerate(atoms) for q in atoms[i + 1:] if abs(dist(p, q) - d) < 0.06 * d]


def draw(pairs, project, color=INK, width=2.0, dash=None):
    """All bonds in one path; project maps a point to (x, y) in pixels."""
    d = "".join("M%.0f %.0fL%.0f %.0f" % (*project(p), *project(q)) for p, q in pairs)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    fig.raw(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"{da}/>')


# diamond: fcc plus half of the tetrahedral sites, cell edge 1
fcc = [p for p in product((0, .5, 1), repeat=3) if p.count(.5) in (0, 2)]
half = [t for t in product((.25, .75), repeat=3) if sum(v > .5 for v in t) % 2 == 0]
P = lambda p: (50 + 140 * (p[0] + 0.38 * p[1]), 208 - 140 * (p[2] + 0.22 * p[1]))
corner = list(product((0, 1), repeat=3))
draw([e for e in bonds(corner, 1)], P, OCHRE, 1, "2 4")
draw(bonds(fcc + half, sqrt(3) / 4), P, INK, 2.4)
for p in fcc + half:
    fig.raw('<circle cx="%.0f" cy="%.0f" r="5" fill="%s"/>' % (*P(p), RED if p in half else INK))
fig.text(146, 24, "diamond", weight="bold")
fig.text(146, 230, "4 neighbours, 154 pm, 3.52 g/cm^3", 13)


# graphite: bond length 1, second layer shifted by one bond
def layer(shift, z):
    out = []
    for i, j in product(range(-3, 4), repeat=2):
        for b in (0, 1):
            x, y = sqrt(3) * (i + j / 2), 1.5 * j + b + shift
            if abs(x) < 2.7 and -2.2 < y < 3.2:
                out.append((x, y, z))
    return out


G = lambda p: (490 + 33 * (p[0] + 0.42 * p[1]), 174 - 33 * (0.36 * p[1] + p[2]))
low, up = layer(0, 0), layer(-1, 335 / 142)
draw(bonds(low, 1), G, BLUE, 1.8)
draw(bonds(up, 1), G, INK, 2.4)
links = [(p, q) for p in low for q in up if dist(p[:2], q[:2]) < 0.01 and abs(p[0]) < 1.8 and -1.6 < p[1] < 1.6]
draw(links, G, RED, 1, "3 4")
fig.text(490, 24, "graphite", weight="bold")
fig.text(490, 230, "3 neighbours, 142 pm; layers 335 pm apart; 2.27 g/cm^3", 13)

# C60: even permutations of three seeds, edge 2
f = (1 + sqrt(5)) / 2
pts = set()
for seed in ((0, 1, 3 * f), (1, 2 + f, 2 * f), (f, 2, 2 * f + 1)):
    for s in product((1, -1), repeat=3):
        a, b, c = (v * k for v, k in zip(seed, s))
        for t in ((a, b, c), (b, c, a), (c, a, b)):
            pts.add(tuple(round(v, 6) + 0.0 for v in t))
assert len(pts) == 60


def turn(p, a, b):
    x, y, z = p
    x, z = x * cos(a) + z * sin(a), -x * sin(a) + z * cos(a)
    return x, y * cos(b) - z * sin(b), y * sin(b) + z * cos(b)


ball = [turn(p, 0.25, 0.30) for p in sorted(pts)]
B = bonds(ball, 2)
assert len(B) == 90
F = lambda p: (146 + 17 * p[0], 350 - 17 * p[1])
draw([b for b in B if b[0][2] + b[1][2] <= 0], F, OCHRE, 1)
draw([b for b in B if b[0][2] + b[1][2] > 0], F, INK, 2.4)
fig.text(146, 264, "buckminsterfullerene, C_{60}", weight="bold")
fig.text(146, 455, "3 neighbours, 12 pentagons, 20 hexagons", 13)

# (6,6) armchair tube: circumference 6 * 3 bond lengths, axis along the zigzag direction
n = 6
R = 3 * n / (2 * pi)
tube = []
for i in range(n):
    for k in range(9):
        for u in ((0, 1) if k % 2 == 0 else (1.5, 2.5)):
            a = (3 * i + u) / R
            tube.append((k * sqrt(3) / 2, R * cos(a), R * sin(a)))
T = lambda p: (490 + 27 * (p[0] - 3.46 + 0.22 * p[2]), 356 - 27 * (p[1] + 0.12 * p[2]))
TB = [(p, q) for i, p in enumerate(tube) for q in tube[i + 1:] if 0.9 < dist(p, q) < 1.06]
draw([b for b in TB if b[0][2] + b[1][2] <= 0], T, OCHRE, 1)
draw([b for b in TB if b[0][2] + b[1][2] > 0], T, INK, 2.4)
fig.text(490, 264, "carbon nanotube, type (6,6)", weight="bold")
fig.text(490, 455, "3 neighbours, a rolled sheet 0.81 nm wide", 13)
fig.save(__file__)
