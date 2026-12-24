"""Simpson's paradox as two lines: recovery rate against share of mild cases.
Used by probability-and-statistics/statistics/correlation-and-causation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY

data = {"treated": ((19, 20), (48, 80)), "untreated": ((72, 80), (10, 20))}
d = Diagram(640, 380)
lo, hi = 0.4, 1.0
at = d.axes(80, 320, 430, 270, [(i / 5, f"{20 * i}%") for i in range(6)],
            [((v - lo) / (hi - lo), f"{v:.0%}") for v in (0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0)],
            "share of mild cases in the group", "recovery rate")
for (name, (mild, severe)), col, dash in zip(data.items(), (BLUE, RED), (None, "7 4")):
    m, s = mild[0] / mild[1], severe[0] / severe[1]
    f = lambda v: (v - lo) / (hi - lo)
    d.line([at(0, f(s)), at(1, f(m))], color=col, lw=2.5, dash=dash)
    share = mild[1] / (mild[1] + severe[1])
    tot = share * m + (1 - share) * s
    x, y = at(share, f(tot))
    d.node(x, y, r=6, fill=col, stroke=col)
    if name == "treated":
        d.text(x - 16, y - 38, f"all treated: {tot:.0%}", color=col, bold=True)
    else:
        d.text(x + 6, y + 26, f"all untreated: {tot:.0%}", color=col, bold=True, anchor="start")
    ex, ey = at(1, f(m))
    d.text(ex + 10, ey, f"{name}", color=col, anchor="start")
d.line([at(.5, 0), at(.5, 1)], color=GREY, dash="3 4", lw=1.2)
d.text(at(.5, 0)[0] + 8, at(.5, .05)[1], "same mix for both", anchor="start", color=INK, size=13)
d.save(__file__)
