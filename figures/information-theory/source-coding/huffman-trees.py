"""Two Huffman trees for the letters of abracadabra, from two ways of breaking the tie in round two.
The merges are run by the script; ties are broken by a preference order.
Used by information-theory/source-coding/huffman-coding."""
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, PALE


def huffman(weights, prefer_merged):
    trees = [(w, 0, s) for s, w in sorted(weights.items())]
    for step in range(1, len(trees)):
        trees.sort(key=lambda t: (t[0], -t[1] if prefer_merged else t[1], str(t[2])))
        x, y, *rest = trees
        trees = rest + [(x[0] + y[0], step, (x, y))]
    return trees[0]


d = Diagram(760, 400)


def draw(tree, x0, gap, title):
    leaves, total = [], [0]

    def place(t, depth):
        w, step, s = t
        y = 70 + 66 * depth
        if step == 0:
            x = x0 + gap * len(leaves)
            leaves.append((s, depth, w))
            d.box(x - 19, y - 19, 38, 38, f"{s} {w}", fill=PALE["ochre"], r=5)
            return x, y
        kids = sorted(s, key=lambda k: (k[1] > 0, k[1], str(k[2])))
        pts = [place(k, depth + 1) for k in kids]
        x = (pts[0][0] + pts[1][0]) / 2
        for bit, (cx, cy) in enumerate(pts):
            d.line([(x, y), (cx, cy)])
            d.text((x + cx) / 2 + (-11 if bit == 0 else 11), (y + cy) / 2 - 5, bit, size=13)
        d.node(x, y, w, fill=PALE["blue"], bold=True)
        d.text(x + 25, y - 12, f"#{step}", size=12, color=GREY, anchor="start")
        total[0] += w
        return x, y

    place(tree, 0)
    mid = x0 + gap * 2
    d.text(mid, 18, title, size=15, bold=True)
    bits = sum(dep * w for _, dep, w in leaves)
    assert bits == total[0]
    d.text(mid, 384, f"inner weights: {total[0]} = total bits", size=13)


w = Counter("abracadabra")
draw(huffman(w, False), 50, 66, "tie: merge b and r")
draw(huffman(w, True), 440, 66, "tie: merge b and cd")
d.save(__file__)
