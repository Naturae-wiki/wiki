"""Ten sorted p-values with the Bonferroni level and the Benjamini-Hochberg line, m = 10,
level 0.05. Used by multiple-testing."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

p = [.001, .008, .012, .021, .024, .041, .09, .27, .48, .76]
m, a, top = len(p), 0.05, 0.1
k = max(i for i in range(1, m + 1) if p[i - 1] <= a * i / m)
d = Diagram(680, 390)
at = d.axes(70, 325, 440, 265, [(i / 10.5, i) for i in range(1, 11)],
            [(v / top, f"{v:.2f}") for v in (0, .02, .04, .06, .08, .1)], xlabel="rank i", ylabel="p-value")
d.line([at(0, 0), at(10 / 10.5, a / top)], color=BLUE, lw=2)
d.line([at(0, a / m / top), at(1, a / m / top)], color=RED, lw=1.8, dash="6 4")
d.text(520, at(0, a / top)[1], "BH line 0.05 i/10", size=13, color=BLUE, anchor="start")
d.text(520, at(0, a / m / top)[1], "Bonferroni 0.005", size=13, color=RED, anchor="start")
for i, v in enumerate(p, 1):
    if v <= top:
        x, y = at(i / 10.5, v / top)
        d.node(x, y, r=5.5, fill=INK if i <= k else "#ffffff")
    else:
        x, y = at(i / 10.5, 0.93)
        d.line([(x, y + 16), (x, y)], arrow=True)
        d.text(x, y + 27, v, size=12)
x = at((k + .5) / 10.5, 0)[0]
d.line([(x, 325), (x, 100)], color=GREY, dash="3 3")
d.text(x - 10, 110, f"{k} rejected by BH (filled)", size=13, anchor="end")
d.save(__file__)
