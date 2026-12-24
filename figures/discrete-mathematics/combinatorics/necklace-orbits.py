"""Orbits of the 16 two-coloured necklaces of four beads under rotation.
Used by discrete-mathematics/combinatorics/counting-up-to-symmetry."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

import math
from itertools import product

orbits, seen = [], set()
for x in sorted(product((0, 1), repeat=4), key=lambda c: (sum(c), c)):
    if x not in seen:
        orb = []
        while x not in orb:
            orb.append(x)
            x = x[-1:] + x[:-1]
        orbits.append(orb)
        seen |= set(orb)
d = Diagram(660, 500)
d.text(190, 22, "colourings in the orbit", bold=True)
d.text(455, 22, "size", bold=True)
d.text(570, 22, "rotations fixing each", bold=True)
for r, orb in enumerate(orbits):
    y = 75 + 77 * r
    for c, x in enumerate(orb):
        cx = 60 + 90 * c
        d.shapes.append(f'<circle cx="{cx}" cy="{y}" r="22" fill="none" stroke="{GREY}"/>')
        for i, v in enumerate(x):
            a = math.pi / 2 - i * math.pi / 2
            d.node(cx + 22 * math.cos(a), y - 22 * math.sin(a), r=8, fill=INK if v else "#ffffff")
        if c + 1 < len(orb):
            d.line([(cx + 34, y), (cx + 56, y)], arrow=True, color=BLUE)
    d.text(455, y, len(orb), size=15)
    d.text(570, y, sum(orb[0][-k:] + orb[0][:-k] == orb[0] for k in range(1, 5)), size=15)
d.save(__file__)
