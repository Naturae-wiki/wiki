"""Schematic colour against stellar mass diagram of nearby galaxies, with invented points: blue cloud,
green valley, red sequence. Used by extragalactic-astronomy/galaxy-types/red-sequence-and-blue-cloud."""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, PALE

random.seed(4)
d = Diagram(640, 380)
f = d.axes(70, 320, 530, 270, [(0.1, "10⁹"), (0.433, "10¹⁰"), (0.767, "10¹¹")], [],
           "stellar mass (solar masses)", "optical colour, redder upwards", size=13)
red = lambda u: 0.66 + 0.16 * u
blue = lambda u: 0.20 + 0.22 * u
quad = [f(0.03, red(0.03) - 0.12), f(0.97, red(0.97) - 0.12), f(0.97, blue(0.97) + 0.17), f(0.03, blue(0.03) + 0.17)]
d.lines.insert(0, '<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in quad) + f' Z" fill="{PALE["green"]}"/>')
for n, mu, su, line, sv, col in ((120, 0.36, 0.17, blue, 0.055, BLUE), (100, 0.66, 0.15, red, 0.028, RED)):
    k = 0
    while k < n:
        u = random.gauss(mu, su)
        if 0.03 < u < 0.97:
            x, y = f(u, line(u) + random.gauss(0, sv))
            if col == RED:
                d.box(x - 2.5, y - 2.5, 5, 5, fill=col, stroke="none")
            else:
                d.node(x, y, r=2.8, fill=col, stroke="none")
            k += 1
for _ in range(14):
    u = random.uniform(0.35, 0.85)
    lo, hi = blue(u) + 0.18, red(u) - 0.13
    x, y = f(u, random.uniform(lo, hi))
    d.box(x - 3, y - 3, 6, 6, fill="#ffffff", stroke=GREEN)
d.text(*f(0.16, 0.86), "red sequence", size=15, color=RED, bold=True)
d.text(*f(0.15, 0.50), "green valley", size=15, color=INK, bold=True)
d.text(*f(0.80, 0.13), "blue cloud", size=15, color=BLUE, bold=True)
d.save(__file__)
