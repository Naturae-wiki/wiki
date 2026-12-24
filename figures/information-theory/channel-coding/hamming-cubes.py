"""Two codes of length 3 on the cube: even parity (distance 2) and repetition (distance 3) with its two balls.
Used by information-theory/channel-coding/hamming-distance-and-error-correction."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

from itertools import product, combinations
W = ["".join(w) for w in product("01", repeat=3)]
dist = lambda a, b: sum(x != y for x, y in zip(a, b))


def cube(d, ox, code, title):
    pos = lambda w: (ox + 130 * int(w[2]) + 62 * int(w[1]), 260 - 130 * int(w[0]) - 48 * int(w[1]))
    near = {w: [c for c in code if dist(w, c) == min(dist(w, k) for k in code)] for w in W}
    for a, b in combinations(W, 2):
        if dist(a, b) == 1:
            inside = near[a] == near[b] and (a in code or b in code) and len(near[a]) == 1
            d.edge(pos(a), pos(b), r=22, lw=5 if inside else 1.2, color=INK if inside else GREY,
                   dash=None if inside else "4 4")
    for w in W:
        fill = "#ffffff" if len(near[w]) > 1 else PALE["blue"] if near[w][0] == code[0] else PALE["ochre"]
        d.node(*pos(w), w, r=22, fill=PALE["green"] if len(code) == 4 and w in code else fill, double=w in code,
               lw=2 if w in code else 1.2, size=13, bold=w in code)
    d.text(ox + 96, 24, title, bold=True)


d = Diagram(680, 330)
even = [w for w in W if w.count("1") % 2 == 0]
cube(d, 70, even, "even parity, d = 2")
cube(d, 410, ["000", "111"], "repetition, d = 3")
d.text(166, 310, "one flip leaves the code: detected", size=13)
d.text(506, 310, "one flip stays in the ball: corrected", size=13)
d.save(__file__)
