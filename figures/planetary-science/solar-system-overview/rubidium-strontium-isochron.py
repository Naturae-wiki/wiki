"""Rubidium-strontium isochron for an invented set of four minerals from one rock. At formation all
share the same 87Sr/86Sr ratio (horizontal line); after 4.56 billion years each point has moved up
and left along a line of slope -1, and the points lie on a line of slope exp(lambda t) - 1, computed
from the rubidium-87 half-life of 48.8 billion years.
Used by content/planetary-science/solar-system-overview/radiometric-age-of-the-solar-system.md."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY

lam = math.log(2) / 48.8           # per billion years
k = math.exp(lam * 4.56) - 1       # growth factor of 87Sr per 87Rb
R0 = 0.699                          # invented initial 87Sr/86Sr
x0s = [0.1, 0.6, 1.2, 1.8]          # invented initial 87Rb/86Sr
d = Diagram(640, 400)
X0, Y0, W, H = 90, 330, 500, 260
xm, ylo, yhi = 2.0, 0.69, 0.84
P = lambda x, y: (X0 + x / xm * W, Y0 - (y - ylo) / (yhi - ylo) * H)
f = d.axes(X0, Y0, W, H, [(i / 4, f"{i * xm / 4:g}") for i in range(5)],
           [((v - ylo) / (yhi - ylo), f"{v:.2f}") for v in (0.70, 0.72, 0.74, 0.76, 0.78, 0.80, 0.82)],
           xlabel="⁸⁷Rb / ⁸⁶Sr", ylabel="⁸⁷Sr / ⁸⁶Sr")
d.line([P(0, R0), P(xm, R0)], color=GREY, dash="5 4")
d.text(P(1.95, R0)[0], P(1.95, R0)[1] - 14, "at formation", size=13, color=GREY, anchor="end")
xs_now = [x / (1 + k) for x in x0s]
d.line([P(0, R0), P(xm, R0 + k * xm)], color=RED)
for a, b in zip(x0s, xs_now):
    d.line([P(a, R0), P(b, R0 + k * b)], color=BLUE, arrow=True, lw=1.2)
    d.node(*P(a, R0), r=5, fill="#ffffff")
    d.node(*P(b, R0 + k * b), r=5, fill=RED, stroke=RED)
d.text(P(0.08, 0.825)[0], P(0.08, 0.825)[1], f"today: slope = e^(λt) − 1 = {k:.4f}", size=13, color=RED, anchor="start")
d.text(P(0.08, 0.825)[0], P(0.08, 0.825)[1] + 20, "intercept = initial ratio", size=13, color=RED, anchor="start")
d.text(X0 + 4, 26, "Four minerals of one rock, t = 4.56 billion years (invented example)", size=13, anchor="start")
d.save(__file__)
