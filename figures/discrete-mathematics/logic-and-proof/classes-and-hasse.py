"""Equal remainder modulo 3 as a block matrix, and the Hasse diagram of the divisors of 12.
Used by content/discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(680, 340)
order = sorted(range(9), key=lambda x: (x % 3, x))
S, ox, oy = 26, 55, 70
d.text(ox + 4.5 * S, 16, "(a) same remainder mod 3", bold=True)
fills = [PALE["blue"], PALE["ochre"], PALE["green"]]
for i, a in enumerate(order):
    d.text(ox - 14, oy + (i + .5) * S, a)
    d.text(ox + (i + .5) * S, oy - 13, a)
    for j, b in enumerate(order):
        rel = (a - b) % 3 == 0
        d.box(ox + j * S, oy + i * S, S, S, fill=fills[a % 3] if rel else "#ffffff", stroke=INK if rel else "#cfc9c2", lw=1)
for c in range(3):
    d.box(ox + 3 * c * S, oy + 3 * c * S, 3 * S, 3 * S, stroke=INK, lw=2.5)
    d.text(ox + (3 * c + 1.5) * S, oy + (3 * c + 1.5) * S, f"[{c}]", size=16, bold=True)
n = 12
D = [x for x in range(1, n + 1) if n % x == 0]
less = {(a, b) for a in D for b in D if a != b and b % a == 0}
covers = {(a, b) for a, b in less if not any((a, c) in less and (c, b) in less for c in D)}
assert len(less) == 12 and len(covers) == 7
pos = {1: (520, 280), 2: (455, 210), 3: (585, 210), 4: (455, 130), 6: (585, 130), 12: (520, 60)}
d.text(520, 16, "(b) divisors of 12", bold=True)
for a, b in sorted(covers):
    d.edge(pos[a], pos[b])
for x, p in pos.items():
    d.node(*p, x, fill=PALE["blue"])
d.text(520, 322, "upwards means: is a multiple of", size=13)
d.text(172, 322, "filled: related pairs", size=13)
d.save(__file__)
