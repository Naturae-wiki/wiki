"""Toy complexity of all 256 strings of 8 bits, found by running every program of the toy machine
(0w prints w; 1rrw prints w repeated r + 2 times) in order of length.
Used by information-theory/information-and-entropy/kolmogorov-complexity."""
import sys
from itertools import product
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, PALE


def run(p):
    if p[0] == "0":
        return p[1:]
    return p[3:] * (int(p[1:3], 2) + 2) if len(p) >= 3 else ""


best = {}
for n in range(1, 10):
    for bits in product("01", repeat=n):
        best.setdefault(run("".join(bits)), "".join(bits))

d = Diagram(720, 470)
X, Y, W, H = 70, 64, 27, 23
four = [format(i, "04b") for i in range(16)]
for i, a in enumerate(four):
    d.text(X - 8, Y + (i + .5) * H, a, size=12, anchor="end", mono=True)
    if i % 2 == 0:
        d.text(X + (i + .5) * W, Y - 12, a, size=12, mono=True)
    for j, b in enumerate(four):
        k = len(best[a + b])
        d.box(X + j * W, Y + i * H, W, H, "" if k == 9 else k, stroke=GREY, lw=.8, bold=True,
              fill={5: PALE["red"], 7: PALE["ochre"], 9: "#ffffff"}[k], size=13)
d.text(X + 8 * W, 22, "last four bits (every second label shown)", size=13, color=GREY)
d.text(12, 44, "first four", size=13, color=GREY, anchor="start")
count = {k: sum(len(best[a + b]) == k for a in four for b in four) for k in (5, 7, 9)}
for (k, col, s, ex), y in zip([(5, "red", "a pair, four times", "01010101"), (7, "ochre", "a block of four, twice", "01100110"),
                               (9, None, "copied out", "01101001")], (90, 210, 330)):
    d.box(530, y - 13, 27, 26, k if k < 9 else "", fill=PALE[col] if col else "#ffffff", stroke=GREY, bold=True)
    d.text(566, y, f"{k} bits: {count[k]} strings", size=14, anchor="start", bold=True)
    d.text(530, y + 26, s, size=13, anchor="start")
    d.text(530, y + 48, ex, size=13, anchor="start", mono=True)
    d.text(530, y + 68, "program " + best[ex], size=13, anchor="start", mono=True)
d.save(__file__)
