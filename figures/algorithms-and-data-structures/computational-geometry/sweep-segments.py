"""Five segments and the sweep line at x = 4, when D ends and A, C become neighbours (page: sweep-line-algorithms)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

S = {"A": ((0, 0), (10, 5)), "B": ((1, 6), (9, 5)), "C": ((3, 4), (11, 0)), "D": ((2, 2), (4, 3)), "E": ((7, 0), (8, 1))}
d = Diagram(720, 400)
P = lambda x, y: (50 + 46 * x, 340 - 46 * y)
for x in range(12):
    d.text(P(x, 0)[0], 382, x, size=12, color=GREY)
d.text(P(11.5, 0)[0], 382, "x", size=13, italic=True)
d.line([(P(4, 0)[0], 30), (P(4, 0)[0], 368)], color=GREY, lw=2, dash="6 4")
d.text(P(4, 0)[0], 17, "sweep line, x = 4", size=13)
off = {"A": (-14, 0), "B": (-14, 0), "C": (0, -16), "D": (-14, 0), "E": (-14, 0)}
for k, (a, b) in S.items():
    c = {"A": BLUE, "C": BLUE, "D": RED}.get(k, INK)
    d.line([P(*a), P(*b)], color=c, lw=2.5, dash="7 4" if k == "D" else None)
    for p in (a, b):
        d.node(*P(*p), r=3.5, fill=c, stroke=c)
    x, y = P(*a)
    d.text(x + off[k][0], y + off[k][1], k, size=15, bold=True)
d.node(*P(5.5, 2.75), r=7, fill="none", stroke=RED, lw=2)
d.text(P(6, 0)[0], P(0, 2.75)[1], "crossing (5.5, 2.75)", size=13, anchor="start")
# status at the line
d.text(645, 60, "status at x = 4", size=13, bold=True)
h = lambda s, x: s[0][1] + (s[1][1] - s[0][1]) * (x - s[0][0]) / (s[1][0] - s[0][0])
rows = sorted((k for k in "ABCD"), key=lambda k: -h(S[k], 4))
for i, k in enumerate(rows):
    d.box(590, 76 + i * 32, 110, 32, f"{k}   {h(S[k], 4):g}" + ("  ends" if k == "D" else ""), size=13,
          fill={"A": PALE["blue"], "C": PALE["blue"], "D": PALE["red"]}.get(k, "#ffffff"))
d.save(__file__)
