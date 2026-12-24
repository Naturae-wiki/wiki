"""Sixteen increments of a binary counter: bits, actual cost and potential (number of ones), all computed.
Used by algorithms-and-data-structures/foundations/amortised-analysis."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from diagram import Diagram, INK, RED, BLUE, PALE

d = Diagram(720, 390)
X, W = 130, 34
d.text(X - 12, 30, "counter value", size=13, anchor="end")
for i in range(5):
    d.text(X - 12, 62 + 26 * i, f"bit {4 - i}", size=13, anchor="end")
flips = lambda v: bin(v ^ (v - 1)).count("1")
BASE = 325
for v in range(17):
    x = X + v * W
    d.text(x + W / 2, 30, v, size=13)
    for i in range(5):
        b = 4 - i
        changed = v and (v ^ (v - 1)) >> b & 1
        d.box(x, 49 + 26 * i, W, 26, v >> b & 1, fill=PALE["ochre"] if changed else "#ffffff", size=14, bold=bool(changed), lw=1)
    phi = bin(v).count("1")
    if v:
        c = flips(v)
        d.box(x + 4, BASE - 22 * c, 12, 22 * c, fill=PALE["red"], stroke=RED)
        d.text(x + 10, BASE + 13, c, size=12, color=RED)
    if phi:
        d.box(x + 18, BASE - 22 * phi, 12, 22 * phi, fill=PALE["blue"], stroke=BLUE, dash="3 2")
    d.text(x + 24, BASE + 13, phi, size=12, color=BLUE)
d.line([(X, BASE), (X + 17 * W, BASE)])
d.box(190, 358, 14, 14, fill=PALE["red"], stroke=RED)
d.text(212, 365, "actual cost: bits flipped", size=13, anchor="start")
d.box(410, 358, 14, 14, fill=PALE["blue"], stroke=BLUE, dash="3 2")
d.text(432, 365, "potential: number of ones", size=13, anchor="start")
d.save(__file__)
