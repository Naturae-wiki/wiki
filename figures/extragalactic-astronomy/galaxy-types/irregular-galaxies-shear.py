"""Fate of two round star-forming patches in a rotating disc after 50 million years: with a
linearly rising rotation curve (left) they keep their shape, with a flat one (right) they are
sheared into arcs. Computed for circular motion. Used by extragalactic-astronomy/galaxy-types/irregular-galaxies."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import math
from diagram import Diagram, INK, RED, BLUE, PALE

S = 48            # pixels per kpc
T = 50 * 1.0227e-3  # 50 Myr in kpc/(km/s)
d = Diagram(720, 420)


def panel(cx, title, sub, speed):
    cy = 215
    for r in (1, 2, 3):
        d.node(cx, cy, r=r * S, fill="none", stroke="#8a837c", lw=0.8)
    d.node(cx, cy, r=3, fill=INK)
    d.text(cx, 24, title, size=16, bold=True)
    d.text(cx, 46, sub, size=13)
    for r0, col, pale in ((1, RED, PALE["red"]), (2.1, BLUE, PALE["blue"])):
        start, end = [], []
        for i in range(49):
            a = 2 * math.pi * i / 48
            x, y = r0 + 0.35 * math.cos(a), 0.35 * math.sin(a)
            r, th = math.hypot(x, y), math.atan2(y, x)
            start.append((cx + S * x, cy - S * y))
            th += speed(r) / r * T
            end.append((cx + S * r * math.cos(th), cy - S * r * math.sin(th)))
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in end)
        d.shapes.append(f'<polygon points="{pts}" fill="{pale}" stroke="{col}" stroke-width="2"/>')
        d.line(start, color=col, lw=1.5, dash="4 3")
    d.text(cx, cy + 3 * S + 16, "circles at 1, 2 and 3 kpc", size=12)


panel(185, "Speed grows with radius", "v = 20 km/s per kpc", lambda r: 20 * r)
panel(535, "Speed constant with radius", "v = 60 km/s everywhere", lambda r: 60)
d.line([(150, 402), (185, 402)], lw=1.5, dash="4 3")
d.text(193, 402, "patch at the start", size=13, anchor="start")
d.box(390, 394, 34, 16, fill=PALE["grey"], lw=2)
d.text(432, 402, "same patch 50 million years later", size=13, anchor="start")
d.save(__file__)
