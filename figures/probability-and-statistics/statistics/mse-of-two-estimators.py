"""Mean squared error of X/n and (X+1)/(n+2) for n = 10 Bernoulli trials, against the true p.
Used by point-estimation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

n, top = 10, 0.03
d = Diagram(620, 380)
at = d.axes(80, 320, 500, 255, [(v / 10, v / 10) for v in range(0, 11, 2)],
            [(v / top, f"{v:.2f}") for v in (0, .01, .02, .03)],
            xlabel="true probability p", ylabel="mean squared error")
ps = [i / 100 for i in range(101)]
d.line([at(p, p * (1 - p) / n / top) for p in ps], color=RED, lw=2.5, dash="7 4")
d.line([at(p, (n * p * (1 - p) + (1 - 2 * p) ** 2) / (n + 2) ** 2 / top) for p in ps], color=BLUE, lw=2.5)
q = n / (8 * n + 4)
for s in (-1, 1):
    p = 0.5 + s * (0.25 - q) ** 0.5
    x, y = at(p, q / n / top)
    d.node(x, y, r=4, fill=INK)
    d.line([(x, y + 6), at(p, 0)], color=GREY, lw=1, dash="3 3")
    d.text(x - s * 8, 305, f"{p:.2f}", size=13, anchor="start" if s < 0 else "end")
d.text(330, 92, "X/n: unbiased", color=RED, size=14)
d.text(330, 212, "(X+1)/(n+2): biased towards 1/2", color=BLUE, size=14)
d.save(__file__)
