"""Gamma densities of the time of the 1st, 2nd, 3rd and 6th call at a rate of 3 per hour.
Used by probability-and-statistics/probability/exponential-and-gamma-distributions."""
import sys
from math import exp, factorial
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

L, TM, FM = 3, 4, 3
f = lambda k, t: L**k * t**(k - 1) / factorial(k - 1) * exp(-L * t)
d = Diagram(660, 370)
X, Y, W, H = 60, 315, 570, 270
to = d.axes(X, Y, W, H, [(t / TM, t) for t in range(5)], [(v / FM, v) for v in range(4)], "time in hours")
d.text(X - 30, 22, "density, per hour", size=13, anchor="start")
pt = lambda k, t: (X + t / TM * W, Y - f(k, t) / FM * H)
ts = [i / 40 for i in range(TM * 40 + 1)]
area = [(X + W / TM, Y)] + [pt(3, t) for t in ts if t >= 1] + [(X + W, Y)]
d.lines.append('<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in area) + f' Z" fill="{PALE["ochre"]}"/>')
for k, c, dash in ((1, BLUE, None), (2, GREEN, "7 4"), (3, RED, None), (6, INK, "2 4")):
    d.line([pt(k, t) for t in ts], color=c, lw=2.5 if k == 3 else 2, dash=dash)
for k, t, dx, dy, s, c in ((1, 0.12, 12, -6, "1st call (exponential)", BLUE), (2, 0.4, 12, -10, "2nd call", GREEN),
                           (3, 0.85, 12, -12, "3rd call", RED), (6, 2.1, 10, -14, "6th call", INK)):
    x, y = pt(k, t)
    d.text(x + dx, y + dy, s, color=c, anchor="start", size=13)
d.text(X + 1.92 / TM * W, Y - 165, "shaded: 3rd call after 1 hour, area 0.423", size=13, anchor="start")
d.line([(X + 1.9 / TM * W, Y - 158), (X + 1.3 / TM * W, Y - 34)], lw=1)
d.save(__file__)
