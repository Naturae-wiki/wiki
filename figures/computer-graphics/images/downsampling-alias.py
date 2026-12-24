"""Aliasing when every second pixel is kept, without and with a [1 2 1]/4 blur first.
Used by content/computer-graphics/images/image-resampling-and-antialiasing.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
from math import cos, pi

d = Diagram(700, 400)
X = lambda n: 60 + n * 38


def plot(y0, gain, title):
    Y = lambda v: y0 - 58 * v
    d.text(60, y0 - 84, title, anchor="start", bold=True)
    d.line([(60, y0), (X(16), y0)], color=GREY, lw=1)
    for v in (-1, 0, 1):
        d.text(48, Y(v), str(v).replace("-", "−"), anchor="end", size=12)
    d.line([(X(i / 10), Y(gain * cos(2 * pi * 3 / 8 * i / 10))) for i in range(161)], color=BLUE, lw=1.3)
    d.line([(X(i / 10), Y(gain * cos(2 * pi / 8 * i / 10))) for i in range(161)], color=RED, lw=2, dash="7 5")
    for n in range(17):
        y = Y(gain * cos(2 * pi * 3 / 8 * n))
        if n % 2:
            d.node(X(n), y, r=3, stroke=BLUE)
        else:
            d.node(X(n), y, r=6, fill=RED, stroke=RED)


plot(110, 1, "keep every second pixel")
plot(290, (1 + cos(2 * pi * 3 / 8)) / 2, "blur first, then keep every second pixel")
for n in range(0, 17, 2):
    d.text(X(n), 362, str(n), size=12)
d.text(X(8), 384, "old pixel n (large dots: kept, small rings: dropped)", size=13)
d.save(__file__)
