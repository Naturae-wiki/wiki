"""Decryption in the toy lattice scheme with q = 97: for each of the 16 subsets of samples and each bit, the
number v - u.s mod q as a dot on a ring. Used in cryptography/public-key-cryptography/post-quantum-cryptography."""
import math
import sys
from itertools import product
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, GREY, INK, OCHRE, PALE

q, s = 97, (23, 58)
A = [(14, 71), (65, 9), (38, 80), (52, 47)]
e = [3, -4, 5, -2]
b = [(x * s[0] + y * s[1] + n) % q for (x, y), n in zip(A, e)]
d = Diagram(640, 430)
cx, cy, R = 320, 215, 130


def at(v, r):
    t = 2 * math.pi * v / q
    return cx + r * math.sin(t), cy - r * math.cos(t)


d.node(cx, cy, r=R, fill="none", lw=1.5)
for v in range(q):
    d.line([at(v, R - (8 if v % 12 == 0 and v < 96 else 4)), at(v, R)], color=GREY, lw=1)
for v in range(0, 96, 12):
    d.text(*at(v, R - 21), v, size=13)
for v in (24.25, 72.75):
    d.line([at(v, R + 4), at(v, R + 50)], color=INK, dash="5 4")
for bit in (0, 1):
    stack = {}
    for r in product((0, 1), repeat=4):
        u = [sum(k * a[i] for k, a in zip(r, A)) % q for i in (0, 1)]
        v = (sum(k * x for k, x in zip(r, b)) + bit * (q // 2)) % q
        w = (v - u[0] * s[0] - u[1] * s[1]) % q
        stack[w] = stack.get(w, 0) + 1
        x, y = at(w, R + 2 + 9 * stack[w])
        here = r == (1, 0, 1, 1)
        if bit:
            d.box(x - 3.5, y - 3.5, 7, 7, fill=INK if here else PALE["ochre"], stroke=INK if here else OCHRE, lw=1.2)
        else:
            d.node(x, y, r=3.8, fill=INK if here else PALE["blue"], stroke=INK if here else BLUE, lw=1.2)
    print(bit, sorted(stack.items()))
d.text(cx, 24, "bit 0 encrypted: 16 circles near 0", color=BLUE, bold=True)
d.text(cx, 408, "bit 1 encrypted: 16 squares near 48", color=OCHRE, bold=True)
d.text(cx, cy - 22, "read as 0", size=14)
d.text(cx, cy + 22, "read as 1", size=14)
d.text(505, 122, "black: the worked", size=13, anchor="start")
d.text(505, 139, "example, 6 and 54", size=13, anchor="start")
d.save(__file__)
