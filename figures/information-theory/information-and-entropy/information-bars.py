"""Entropies of the fault and warning lamp example, drawn as bars to scale and computed from the joint table.
Used by information-theory/information-and-entropy/mutual-information."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

from math import log2
J = {(0, 0): .5, (0, 1): .25, (1, 1): .25}
H = lambda ps: -sum(p * log2(p) for p in ps if p)
hx = H([sum(v for k, v in J.items() if k[0] == i) for i in (0, 1)])
hy = H([sum(v for k, v in J.items() if k[1] == i) for i in (0, 1)])
hxy = H(J.values())
i = hx + hy - hxy
S, x0 = 380, 110
d = Diagram(720, 250)
d.text(x0 - 12, 40, "joint", anchor="end", size=14)
d.box(x0, 22, hxy * S, 36, f"H(X, Y) = {hxy:.3f}", fill=PALE["grey"])
d.text(x0 - 12, 95, "fault X", anchor="end")
d.box(x0, 77, hx * S, 36, f"H(X) = {hx:.3f}", fill=PALE["blue"])
d.text(x0 - 12, 150, "lamp Y", anchor="end")
d.box(x0 + (hx - i) * S, 132, hy * S, 36, f"H(Y) = {hy:.3f}", fill=PALE["ochre"])
xs = [x0, x0 + (hx - i) * S, x0 + hx * S, x0 + hxy * S]
d.text(x0 - 12, 205, "parts", anchor="end")
for a, b, s, f in ((0, 1, f"H(X | Y)\n{hx - i:.3f}", PALE["blue"]), (1, 2, f"I(X; Y)\n{i:.3f}", PALE["green"]),
                   (2, 3, f"H(Y | X)\n{hy - i:.3f}", PALE["ochre"])):
    d.box(xs[a], 187, xs[b] - xs[a], 44, s, fill=f, size=13)
for x in xs[1:3]:
    d.line([(x, 14), (x, 240)], dash="4 4", color=GREY)
d.save(__file__)
