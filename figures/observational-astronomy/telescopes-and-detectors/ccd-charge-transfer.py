"""Three-phase clocking in a CCD: at each step the gate voltages change so that the potential well
holding a charge packet moves one gate to the right; three steps move it one whole pixel.
Used by observational-astronomy/telescopes-and-detectors/ccd-detectors."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY, PALE

d = Diagram(660, 440)
x0, gw, ng = 100, 52, 9                  # 9 gates = 3 pixels of 3 phases
phases = ["φ1", "φ2", "φ3"]
for row, (high, title) in enumerate([((0,), "t1: φ1 high"), ((0, 1), "t2: φ1 and φ2 high"), ((1,), "t3: φ2 high")]):
    y = 40 + row * 125
    d.text(20, y + 40, title, size=13, anchor="start")
    for g in range(ng):
        ph = g % 3
        d.box(x0 + 60 + g * gw, y, gw - 4, 16, phases[ph], fill=PALE["blue"] if ph in high else PALE["grey"], size=12)
    # potential profile: deep under high gates
    pts = []
    for g in range(ng):
        ph = g % 3
        depth = 50 if ph in high else 20
        xa, xb = x0 + 60 + g * gw, x0 + 60 + (g + 1) * gw - 4
        pts += [(xa, y + 22 + depth), (xb, y + 22 + depth)]
    d.line(pts, color=INK, lw=1.5)
    # charge packet in the well of the middle pixel
    gates = [3 + h for h in high]
    xa = x0 + 60 + min(gates) * gw + 4; xb = x0 + 60 + (max(gates) + 1) * gw - 8
    d.box(xa, y + 22 + 50 - 14, xb - xa, 12, fill=RED, stroke=RED, lw=0)
for p in range(3):
    xa = x0 + 60 + 3 * p * gw; xb = xa + 3 * gw - 4
    d.line([(xa, 425), (xb, 425)], color=GREY, lw=1)
    d.text((xa + xb) / 2, 412, f"pixel {p + 1}", size=12, color=GREY)
d.text(20, 100, "lower line:", size=12, color=GREY, anchor="start")
d.text(20, 116, "deeper well", size=12, color=GREY, anchor="start")
d.box(20, 136, 30, 10, fill=RED, stroke=RED, lw=0)
d.text(56, 141, "electrons", size=12, color=RED, anchor="start")
d.save(__file__)
