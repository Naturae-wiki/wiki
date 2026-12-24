"""Noise bits against multiplicative depth, with and without refreshing (bootstrapping), in a model.
Used by content/cryptography/public-key-cryptography/homomorphic-encryption.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE

FRESH, AFTER, LIMIT, DEPTH, TOP = 10, 20, 99, 8, 160
d = Diagram(700, 390)
at = d.axes(60, 335, 590, 290, [(k / DEPTH, k) for k in range(DEPTH + 1)],
            [(b / TOP, b) for b in range(0, TOP + 1, 40)], "multiplicative depth")
d.text(20, 18, "noise in bits", size=13, anchor="start")
pt = lambda k, b: at(k / DEPTH, b / TOP)
d.line([pt(0, LIMIT), pt(DEPTH, LIMIT)], dash="6 4")
d.text(pt(DEPTH, 0)[0], pt(0, LIMIT)[1] - 14, "above this line decryption fails", size=13, anchor="end")

plain = [(k, FRESH * 2**k) for k in range(5)]
d.line([pt(*q) for q in plain], color=RED, lw=2, dash="3 4")
for q in plain:
    x, y = pt(*q)
    d.box(x - 5, y - 5, 10, 10, fill=RED, stroke=RED)
x, y = pt(4, 160)
d.text(x + 14, y, "no refresh: 160 bits", size=13, anchor="start", color=RED)

path, b = [(0, FRESH)], FRESH
for k in range(1, DEPTH + 1):
    if 2 * b > LIMIT:
        b = AFTER
        path.append((k - 1, b))
    b *= 2
    path.append((k, b))
d.line([pt(*q) for q in path], color=BLUE, lw=2.5)
for q in path:
    d.node(*pt(*q), r=4, fill=BLUE, stroke=BLUE)
x, y = pt(5, 50)
d.text(x + 10, pt(5, 66)[1], "refresh", size=13, anchor="start", color=BLUE)
d.save(__file__)
