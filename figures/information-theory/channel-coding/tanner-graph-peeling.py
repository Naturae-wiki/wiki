"""Tanner graph of a (2,4)-regular code of length 10; the peeling decoder recovers bits 1, 2, 6, 10.
Used by information-theory/channel-coding/low-density-parity-check-codes."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

CHECKS = {"A": (1, 2, 3, 4), "B": (1, 5, 6, 7), "C": (2, 5, 8, 9), "D": (3, 6, 8, 10), "E": (4, 7, 9, 10)}
WORD = [int(c) for c in "1100100111"]
lost = {1, 2, 6, 10}
x = {i + 1: b for i, b in enumerate(WORD) if i + 1 not in lost}
found, turn = {}, 0
while len(x) < 10:
    turn += 1
    new = {}
    for c, bits in CHECKS.items():
        u = [b for b in bits if b not in x]
        if len(u) == 1:
            new[u[0]] = (sum(x[b] for b in bits if b in x) % 2, c, turn)
    assert new
    for b, (v, c, t) in new.items():
        x[b], found[b] = v, (c, t)
assert [x[i + 1] for i in range(10)] == WORD

d = Diagram(720, 330)
bx = lambda i: 50 + (i - 1) * 69
cx = lambda c: 110 + "ABCDE".index(c) * 125
for c, bits in CHECKS.items():
    for b in bits:
        use = found.get(b, ("", 0))[0] == c
        d.line([(bx(b), 105), (cx(c), 245)], color=RED if use else GREY, lw=3.5 if use else 1.2)
for i in range(1, 11):
    f = found.get(i)
    d.node(bx(i), 90, x[i], fill=PALE["ochre"] if f else "#ffffff", lw=2.5 if f else 1.5, stroke=RED if f else INK)
    d.text(bx(i), 58, f"bit {i}", size=13)
    if f:
        d.text(bx(i), 36, f"round {f[1]}", size=13, color=RED, bold=True)
for c in CHECKS:
    d.box(cx(c) - 17, 245, 34, 34, c, fill=PALE["blue"])
    ts = [t for k, t in found.values() if k == c]
    d.text(cx(c), 297, f"used in round {ts[0]}" if ts else "confirms", size=13)
d.text(360, 14, "thick red edge: the check that recovers a lost bit", size=13)
d.save(__file__)
