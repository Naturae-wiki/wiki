"""Pairs (private key x, nonce k) modulo 23 that agree with one Schnorr signature, s = k + e x, for two signatures
made with the same nonce: each leaves 23 candidates, together they leave one.
Used by content/cryptography/public-key-cryptography/digital-signatures.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREY, PALE

q, x, k = 23, 7, 5
sigs = [(e, (k + e * x) % q) for e in (4, 9)]
sets = [{(u, (s - e * u) % q) for u in range(q)} for e, s in sigs]
common = sets[0] & sets[1]
assert common == {(x, k)}

d = Diagram(700, 416)
c, x0, y0 = 15, 60, 366
for i in range(q):
    d.line([(x0 + i * c, y0), (x0 + i * c, y0 - 22 * c)], color=PALE["grey"], lw=1)
    d.line([(x0, y0 - i * c), (x0 + 22 * c, y0 - i * c)], color=PALE["grey"], lw=1)
    if i % 5 == 0:
        d.text(x0 + i * c, y0 + 18, i, size=12)
        d.text(x0 - 18, y0 - i * c, i, size=12)
d.text(x0 + 11 * c, y0 + 38, "private key x", size=13)
d.text(x0, 10, "nonce k", size=13)


def dot(X, Y):
    d.node(X, Y, r=4, fill=BLUE, stroke=BLUE)


def cross(X, Y):
    d.line([(X - 4, Y - 4), (X + 4, Y + 4)], color=OCHRE, lw=2.4)
    d.line([(X - 4, Y + 4), (X + 4, Y - 4)], color=OCHRE, lw=2.4)


for S, mark in zip(sets, (dot, cross)):
    for u, v in S:
        if (u, v) not in common:
            mark(x0 + u * c, y0 - v * c)
X, Y = x0 + x * c, y0 - k * c
d.box(X - 7, Y - 7, 14, 14, fill=RED, stroke=INK)
for i, ((e, s), mark) in enumerate(zip(sigs, (dot, cross))):
    mark(430, 90 + 60 * i)
    d.text(448, 90 + 60 * i, f"signature {i + 1}: e = {e}, s = {s}", anchor="start")
    d.text(448, 110 + 60 * i, f"k = {s} − {e}x mod 23", anchor="start", size=13, color=GREY)
d.box(423, 205, 14, 14, fill=RED)
d.text(448, 212, f"both: x = {x}, k = {k}", anchor="start", bold=True)
d.save(__file__)
