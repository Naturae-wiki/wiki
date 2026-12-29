"""Schematic of the Bullet Cluster (1E 0657-56): gas clouds, mass peaks and galaxies after the
collision. The three gas-to-mass offsets (150, 200 and 400 kpc) are the measured ones; the
separation of the two halves and the sizes and the alignment are only indicative.
Used by content/extragalactic-astronomy/groups-and-clusters/galaxy-cluster-masses.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

d = Diagram(700, 290)
Y = 140
E = lambda x, y, rx, ry, fill, stroke, dash="": d.shapes.append(
    f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{dash}/>')
DASH = ' stroke-dasharray="6 4"'
E(250, Y, 80, 52, PALE["red"], RED)
E(515, Y, 30, 22, PALE["red"], RED)
E(130, Y, 105, 72, "none", BLUE, DASH)
E(585, Y, 62, 48, "none", BLUE, DASH)
for x, y in [(75, 112), (100, 178), (150, 100), (60, 150), (160, 178), (120, 122), (598, 116), (612, 150), (562, 168), (590, 168)]:
    E(x, y, 5, 3, INK, INK)


def peak(x, y):
    d.line([(x - 7, y), (x + 7, y)], color=BLUE, lw=3)
    d.line([(x, y - 7), (x, y + 7)], color=BLUE, lw=3)
    d.shapes += d.lines[-2:]


peak(170, Y); peak(70 + 20, Y); peak(575, Y)
d.text(268, Y, "hot gas", color=RED)
d.text(485, 102, "gas bullet", color=RED)


def span(x0, x1, y, s):
    d.line([(x0, y), (x1, y)])
    for x in (x0, x1):
        d.line([(x, y - 5), (x, y + 5)])
    d.text((x0 + x1) / 2, y + 14, s, size=13)


span(170, 250, 226, "200 kpc"); span(90, 250, 252, "400 kpc"); span(515, 575, 226, "150 kpc")
d.text(140, 46, "main cluster: two mass peaks", color=BLUE)
d.text(575, 70, "subcluster mass peak", color=BLUE)
d.line([(610, 24), (680, 24)], arrow=True)
d.text(600, 24, "motion of the subcluster", size=13, anchor="end")
d.save(__file__)
