"""Prefix code with word lengths 2, 2, 3, 3, 3, 4 built by the interval construction: the code tree,
and below it the share of the 16 words of length 4 that each codeword blocks.
Used by information-theory/source-coding/prefix-codes."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

lengths, top = [2, 2, 3, 3, 3, 4], 4
start, words = 0, []
for l in lengths:
    words.append(format(start >> (top - l), f"0{l}b"))
    start += 2 ** (top - l)
print(words, start, "of", 2 ** top)
d = Diagram(760, 400)
X0, W, Y0, H = 90, 40, 36, 62


def pos(w):
    span = 2 ** (top - len(w))
    return X0 + W * ((int(w, 2) if w else 0) + .5) * span, Y0 + len(w) * H


nodes = {w[:k] for w in words for k in range(len(w) + 1)} | {"1111"}
for w in sorted(nodes, key=len):
    x, y = pos(w)
    if w:
        px, py = pos(w[:-1])
        d.line([(px, py), (x, y)], dash="5 4" if w == "1111" else None, color=GREY if w == "1111" else INK)
        side = -1 if w[-1] == "0" else 1
        d.text((px + x) / 2 + side * 11, (py + y) / 2 - 5, w[-1], size=13)
    if w not in words:
        d.node(x, y, r=5, fill="#ffffff", stroke=GREY if w == "1111" else INK)
yb = Y0 + top * H + 44
for w in words:
    x, y = pos(w)
    span = 2 ** (top - len(w)) * W
    d.line([(x, y + 13), (x, yb - 3)], dash="2 4", color=GREY)
    d.box(x - 27, y - 13, 54 if len(w) < 4 else 50, 26, w, fill=PALE["ochre"], r=5, bold=True)
    d.box(x - span / 2, yb, span, 30, f"{span // W}/16", fill=PALE["blue"])
x, _ = pos("1111")
d.box(x - W / 2, yb, W, 30, "free", size=12, dash="4 3", stroke=GREY)
for k in range(top + 1):
    d.text(30, Y0 + k * H, k, size=13, color=GREY)
d.text(30, 14, "depth", size=13, color=GREY)
d.text(20, yb + 15, "share", size=13, anchor="start")
d.text(410, yb + 50, "4/16 + 4/16 + 2/16 + 2/16 + 2/16 + 1/16 = 15/16", size=14)
d.save(__file__)
