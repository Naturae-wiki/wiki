"""Left: the distributions p and q of the example. Right: the terms p log2(p/q), whose sum is D(p||q).
Used by information-theory/information-and-entropy/relative-entropy."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

from math import log2
p, q = [1/2, 1/4, 1/8, 1/8], [1/8, 1/2, 1/8, 1/4]
d = Diagram(740, 310)
f = d.axes(50, 260, 290, 200, [], [(0, "0"), (.25, "1/8"), (.5, "1/4"), (1, "1/2")], "", "probability")
for i, s in enumerate("ABCD"):
    x = 65 + i * 70
    for k, (v, c) in enumerate(((p[i], PALE["blue"]), (q[i], PALE["ochre"]))):
        h = v * 400
        d.box(x + k * 25, 260 - h, 25, h, "pq"[k], fill=c, size=13)
    d.text(x + 25, 276, s, bold=True)
t = [a * log2(a / b) for a, b in zip(p, q)] 
t.append(sum(t))
Y, S = 200, 140
d.line([(440, Y), (725, Y)])
d.text(440, 24, "contribution in bits", size=13, anchor="start")
for v in (-.25, 0, .5, 1):
    d.text(432, Y - v * S, f"{v:g}", size=12, anchor="end")
    d.line([(436, Y - v * S), (440, Y - v * S)])
d.line([(440, Y - S), (440, Y + .25 * S)])
for i, v in enumerate(t):
    x = 452 + i * 55
    d.box(x, Y - max(v, 0) * S, 38, abs(v) * S, fill=PALE["green"] if i == 4 else PALE["blue"] if v > 0 else PALE["red"])
    d.text(x + 19, Y - v * S + (-10 if v >= 0 else 12), f"{v:+.3f}" if v else "0", size=13)
    d.text(x + 19, 276, "ABCD"[i] if i < 4 else "sum", bold=True)
d.save(__file__)
