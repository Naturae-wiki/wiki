"""A 414 by 162 rectangle cut greedily into squares; the squares follow the divisions of Euclid's algorithm (computed).
Used by discrete-mathematics/number-theory/euclidean-algorithm."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from diagram import Diagram, PALE

d = Diagram(775, 350)
S, x, y, w, h = 1.6, 56, 50, 414, 162
fills = ["blue", "ochre", "green", "red"]
d.text(56 + w * S / 2, 28, "414", size=14)
d.text(46, 50 + h * S / 2, "162", size=14, anchor="end")
step = 0
while w and h:
    b = min(w, h)
    q = max(w, h) // b
    for k in range(q):
        label = b if b > 18 else ""
        d.box(x, y, b * S, b * S, label, fill=PALE[fills[step]], size=16)
        if w >= h:
            x, w = x + b * S, w - b
        else:
            y, h = y + b * S, h - b
    if b == 18:
        d.text(x + 40, y - 14, "18", size=14, anchor="start")
        d.line([(x + 37, y - 14), (x + 6, y - 14)], arrow=True)
    step += 1
d.text(56 + 414 * S / 2, 334, "squares used: 2 of side 162, 1 of side 90, 1 of side 72, 4 of side 18", size=14)
d.save(__file__)
