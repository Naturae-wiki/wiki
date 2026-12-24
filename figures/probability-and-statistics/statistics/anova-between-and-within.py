"""Twelve measurements in three groups, with group means, the grand mean, and the sums of
squares between and within. Used by analysis-of-variance."""
from statistics import mean
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

groups = {"A": [3, 5, 7, 5], "B": [6, 9, 5, 8], "C": [8, 11, 9, 8]}
grand = mean(v for g in groups.values() for v in g)
ssb = sum(len(g) * (mean(g) - grand) ** 2 for g in groups.values())
ssw = sum((v - mean(g)) ** 2 for g in groups.values() for v in g)
d = Diagram(700, 390)
at = d.axes(60, 340, 500, 285, [((2 * k + 1) / 6, f"group {n}") for k, n in enumerate(groups)],
            [(v / 12, v) for v in range(0, 13, 2)], ylabel="measured value")
y = at(0, grand / 12)[1]
d.line([(60, y), (560, y)], color=RED, dash="7 4")
d.text(568, y, f"grand mean {grand:g}", size=13, color=RED, anchor="start")
for k, g in enumerate(groups.values()):
    mu = mean(g)
    x, ym = at((2 * k + 1) / 6, mu / 12)
    d.line([(x - 65, ym), (x + 65, ym)], color=BLUE, lw=3)
    d.text(x + 62, ym - 13, f"mean {mu:g}", size=13, color=BLUE, anchor="end" if k != 1 else "end")
    for j, v in enumerate(g):
        px, py = x - 58 + 22 * j, at(0, v / 12)[1]
        d.line([(px, py), (px, ym)], color=GREY, lw=1.3)
        d.node(px, py, r=5, fill=PALE["ochre"])
d.text(75, 72, f"between: {ssb:g}   within: {ssw:g}   total: {ssb + ssw:g}", size=14, anchor="start")
d.save(__file__)
