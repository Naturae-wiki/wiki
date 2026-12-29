"""Rb-Sr isochron for the illustrative granite of the page 'Principles of radiometric dating'
(geology/stratigraphy-and-dating/radiometric-dating-principles): four minerals, the fitted
isochron and the horizontal line of the initial ratio at the time the rock closed."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, INK, RED, BLUE, GREY

x = np.array([0.20, 1.00, 2.00, 3.50])
y = np.array([0.7070, 0.7189, 0.7337, 0.7560])
m, c = np.polyfit(x, y, 1)
lam = np.log(2) / 4.7e10
age = np.log(1 + m) / lam / 1e9

d = Diagram(640, 400)
x0, x1, y0, y1 = 0.0, 4.0, 0.700, 0.760
xt = [((v - x0) / (x1 - x0), f"{v:.0f}") for v in range(0, 5)]
yt = [((v - y0) / (y1 - y0), f"{v:.2f}") for v in (0.70, 0.72, 0.74, 0.76)]
f = d.axes(90, 330, 500, 270, xt, yt, xlabel="⁸⁷Rb/⁸⁶Sr (measured today)", ylabel="⁸⁷Sr/⁸⁶Sr (measured today)")
P = lambda a, b: f((a - x0) / (x1 - x0), (b - y0) / (y1 - y0))
d.line([P(0, c), P(3.9, c)], color=GREY, dash="5 4")
d.text(*P(2.6, c + 0.0025), "initial ratio, all minerals at closure", size=12, color=GREY)
d.line([P(0, c), P(3.9, c + m * 3.9)], color=RED, lw=2)
for a, b, n in zip(x, y, ["plagioclase", "hornblende", "biotite", "K-feldspar"]):
    d.line([P(a, c), P(a, b - 0.0018)], color=BLUE, dash="2 3", arrow=True)
    d.node(*P(a, b), r=5, fill=INK)
    d.text(P(a, b)[0] - 10, P(a, b)[1] - 16, n, size=12, anchor="end")
d.text(*P(2.0, 0.754), f"slope = e^(λt) − 1 = {m:.4f}", size=13, color=RED, anchor="end")
d.text(*P(2.0, 0.749), f"t = {age:.2f} billion years", size=13, color=RED, anchor="end")
d.text(*P(0.08, 0.7015), f"intercept {c:.4f}", size=12, anchor="start")
d.save(__file__)
