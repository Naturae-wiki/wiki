"""Schematic edge-on section of a starburst galaxy with a wind: gas flows in along the disc, stars form in the compact
centre, and supernova-heated gas escapes along the poles, carrying cooler clouds. Speeds are the ranges for hot, warm
and cold gas in the review by Bluck (arXiv 2608.07247). Not to scale.
Used by extragalactic-astronomy/interactions-and-mergers/starburst-galaxies."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, PALE

d = Diagram(660, 400)
cx, cy = 230, 200
d.shapes.append(f'<path d="M30 {cy} Q{cx} {cy - 44} 430 {cy} Q{cx} {cy + 44} 30 {cy} Z" fill="{PALE["blue"]}" '
                f'stroke="{BLUE}" stroke-width="1.5"/>')
for s in (-1, 1):
    y1 = cy + s * 175
    d.shapes.append(f'<path d="M{cx - 22} {cy + s * 14} L{cx - 95} {y1} L{cx + 95} {y1} L{cx + 22} {cy + s * 14} Z" '
                    f'fill="{PALE["red"]}" stroke="{RED}" stroke-width="1.2" stroke-dasharray="5 4"/>')
    for dx in (-48, 0, 48):
        a, b = (cx + dx * 0.45, cy + s * 50), (cx + dx * 1.25, cy + s * 160)
        d.shapes.append(f'<path d="M{a[0]:.0f} {a[1]} L{b[0]:.0f} {b[1]}" stroke="{RED}" stroke-width="2"/>')

        d._head(b[0], b[1], math.atan2(b[1] - a[1], b[0] - a[0]), RED, size=11)
    for dx, dy in ((-26, 120), (53, 105), (-14, 78), (29, 142)):
        d.shapes.append(f'<ellipse cx="{cx + dx}" cy="{cy + s * dy}" rx="7" ry="5" fill="{OCHRE}"/>')
d.shapes.append(f'<ellipse cx="{cx}" cy="{cy}" rx="28" ry="15" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
for dx, dy in ((-14, 0), (-4, -6), (6, 4), (14, -3), (-3, 7)):
    d.shapes.append(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="2.5" fill="{INK}"/>')
for s in (-1, 1):
    d.shapes.append(f'<path d="M{cx + s * 160} {cy} L{cx + s * 48} {cy}" stroke="{BLUE}" stroke-width="2.5"/>')
    d._head(cx + s * 44, cy, math.pi if s > 0 else 0, BLUE, size=12)


def label(y, title, text, target, color):
    d.shapes.append(f'<path d="M442 {y} L{target[0]} {target[1]}" stroke="{color}" stroke-width="1"/>')
    d.text(448, y, title, size=14, anchor="start", bold=True, color=color)
    for i, row in enumerate(text.split("\n")):
        d.text(448, y + 18 * (i + 1), row, size=13, anchor="start")


label(50, "Hot wind", "500 to 1000 km/s", (316, 50), RED)
label(112, "Cooler clouds", "warm: 200 to 500 km/s\ncold: 50 to 300 km/s", (cx + 60, cy - 105), OCHRE)
label(200, "Gas in the disc", "loses angular momentum\nand flows inwards", (412, 200), BLUE)
label(290, "Starburst", "dense gas, young clusters,\nfrequent supernovae", (255, 209), INK)
d.save(__file__)
