"""Shift cipher on four messages: which key turns each message into each ciphertext, and what Eve
believes before and after seeing ciphertext 0, with four keys and with three (computed by Bayes' rule).
Used by cryptography/symmetric-cryptography/perfect-secrecy-and-the-one-time-pad."""
import sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, BLUE, OCHRE

PRIOR = [F(1, 2), F(1, 4), F(1, 8), F(1, 8)]
d = Diagram(760, 470)
for ox, nkeys, title in ((20, 4, "(a) Four keys: 0, 1, 2, 3"), (400, 3, "(b) Three keys: 0, 1, 2")):
    d.text(ox, 18, title, bold=True, anchor="start")
    d.text(ox + 190, 46, "ciphertext", size=13)
    for c in range(4):
        d.text(ox + 118 + 48 * c, 68, c, bold=True)
    for m in range(4):
        y = 82 + 32 * m
        d.text(ox + 78, y + 16, f"message {m}", size=13, anchor="end")
        for c in range(4):
            k = (c - m) % 4
            d.box(ox + 94 + 48 * c, y, 48, 32, f"key {k}" if k < nkeys else "none", size=13,
                  fill=PALE["ochre"] if c == 0 else "#ffffff")
    joint = [PRIOR[m] * F(1, nkeys) * ((0 - m) % 4 < nkeys) for m in range(4)]
    post = [j / sum(joint) for j in joint]
    at = d.axes(ox + 40, 430, 290, 160, [], [(0, "0"), (F(1, 2) / F(4, 5), "1/2")])
    for m in range(4):
        for j, (v, fill) in enumerate(((PRIOR[m], "#ffffff"), (post[m], PALE["ochre"]))):
            h, x = float(v) * 200, ox + 50 + 72 * m + 30 * j
            if v:
                d.box(x, 430 - h, 28, h, fill=fill)
            d.text(x + 14, 430 - h - 11, v, size=13)
        d.text(ox + 79 + 72 * m, 446, m, bold=True)
    d.box(ox + 170, 240, 14, 14)
    d.text(ox + 192, 247, "before", size=13, anchor="start")
    d.box(ox + 170, 262, 14, 14, fill=PALE["ochre"])
    d.text(ox + 192, 269, "after seeing ciphertext 0", size=13, anchor="start")
    d.text(ox + 185, 463, "message", size=13)
d.save(__file__)
