"""Delay-Doppler geometry of a radar echo from a rotating sphere, seen from the radar: circles of equal
delay are centred on the sub-radar point, strips of equal Doppler shift run parallel to the projected
spin axis, and two points mirrored across the Doppler equator share delay and Doppler.
Used by planetary-science/exploration-methods/planetary-radar."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY, PALE

d = Diagram(660, 400)
cx, cy, R = 230, 200, 150
circ = lambda r: [(cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t))) for t in range(0, 361, 4)]
d.line(circ(R), color=INK, lw=1.8)
for k, rr in enumerate((0.45, 0.75, 0.93)):  # equal-delay rings, radius = R sin(angle from sub-radar point)
    d.line(circ(R * rr), color=BLUE, lw=1.2)
for u in (-0.66, -0.33, 0.33, 0.66):        # equal-Doppler strips: x = const
    h = R * math.sqrt(1 - u * u)
    d.line([(cx + u * R, cy - h), (cx + u * R, cy + h)], color=RED, lw=1.2, dash="5 3")
d.line([(cx, cy - R - 25), (cx, cy + R + 10)], color=INK, lw=1.5, arrow=False)   # projected spin axis
d.line([(cx - R - 10, cy), (cx + R + 10, cy)], color=GREY, lw=1, dash="2 3")      # Doppler equator
d.line([(cx - 40, cy - R - 18), (cx + 40, cy - R - 18)], color=INK, lw=1.5, arrow=True)
d.text(cx + 48, cy - R - 18, "rotation", size=13, anchor="start")
d.node(cx, cy, "", r=4, fill=INK)
# mirrored pair on ring 0.75, strip +0.33
x = cx + 0.33 * R; yy = math.sqrt(0.75 ** 2 - 0.33 ** 2) * R
for s, lab in ((-1, "A"), (1, "B")):
    d.node(x, cy + s * yy, "", r=5, fill=GREEN)
    d.text(x + 12, cy + s * yy, lab, size=14, bold=True, anchor="start", color=GREEN)
lx = 410
d.text(lx, 70, "Seen from the radar", size=14, bold=True, anchor="start")
d.line([(lx, 105), (lx + 30, 105)], color=BLUE, lw=1.5); d.text(lx + 38, 105, "equal delay (range)", size=13, anchor="start")
d.line([(lx, 135), (lx + 30, 135)], color=RED, lw=1.5, dash="5 3"); d.text(lx + 38, 135, "equal Doppler shift", size=13, anchor="start")
d.line([(lx, 165), (lx + 30, 165)], color=INK, lw=1.5); d.text(lx + 38, 165, "projected spin axis", size=13, anchor="start")
d.line([(lx, 195), (lx + 30, 195)], color=GREY, lw=1, dash="2 3"); d.text(lx + 38, 195, "Doppler equator", size=13, anchor="start")
d.text(lx, 240, "Centre dot: sub-radar point,", size=13, anchor="start")
d.text(lx, 260, "the nearest point, echo first.", size=13, anchor="start")
d.text(lx, 290, "A and B: same delay and same", size=13, anchor="start")
d.text(lx, 310, "Doppler, so their echoes mix", size=13, anchor="start")
d.text(lx, 330, "(north-south ambiguity).", size=13, anchor="start")
d.text(cx - R + 10, cy + R + 28, "approaching limb: blueshift", size=12, anchor="middle")
d.text(cx + R - 10, cy + R + 28, "receding limb: redshift", size=12, anchor="middle")
d.save(__file__)
