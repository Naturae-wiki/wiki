"""Stellar occultation chords in the sky plane and the light curve of one station.

Left: the limb of the occulting body (a circle of radius R, here the 470 km radius found in the
worked example) with the tracks of the star seen from five stations; each track inside the limb is
a chord, the two outside are misses. Right: the square-well light curve recorded at station B.
Used by content/planetary-science/exploration-methods/stellar-occultations-by-solar-system-bodies.md
"""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(760, 360)
cx, cy, s = 235, 192, 0.24          # pixels per km
R = 470.0
d.lines.append(f'<circle cx="{cx}" cy="{cy}" r="{R * s:.1f}" fill="{PALE["grey"]}" stroke="{INK}" stroke-width="1.5"/>')
stations = [("miss", -540), ("A", -250), ("B", 100), ("C", 330), ("miss", 540)]  # offsets in km, + is south
for name, y in stations:
    py = cy + y * s
    d.line([(cx - 175, py), (cx + 175, py)], color=GREY, lw=1, dash="4 4")
    if abs(y) < R:
        h = math.sqrt(R * R - y * y) * s
        d.line([(cx - h, py), (cx + h, py)], color=RED, lw=2.5)
        d.node(cx - h, py, r=3.5, fill=INK); d.node(cx + h, py, r=3.5, fill=INK)
    d.text(cx - 182, py, name, size=13, anchor="end")
d.line([(cx - 60, 36), (cx + 60, 36)], arrow=True)
d.text(cx, 18, "motion of the star relative to the body", size=13)
d.text(cx, 345, "sky plane: chords (solid) end at disappearance and reappearance", size=13)
# light curve for station B
ax = d.axes(470, 290, 260, 190, [(0.15, "t1"), (0.85, "t2")], [(0, "0"), (0.8, "1")],
            xlabel="time at station B", ylabel="stellar flux")
pts = [ax(0, 0.8), ax(0.15, 0.8), ax(0.15, 0.06), ax(0.85, 0.06), ax(0.85, 0.8), ax(1, 0.8)]
d.line(pts, color=BLUE, lw=2)
d.text(600, 225, "star hidden", size=13)
d.text(600, 245, "duration = chord length / v", size=13)
d.save(__file__)
