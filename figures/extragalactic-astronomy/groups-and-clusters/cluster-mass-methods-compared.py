"""Published cluster masses from different methods, with error bars.
Left: total M200 of the Bullet Cluster from galaxy velocities (caustic, virial, Jeans) and from
lensing, as compiled by Cho et al. (arXiv 2512.03150). Right: ratio of X-ray hydrostatic to
weak-lensing mass in five cluster samples, as compiled by Braspenning et al. (arXiv 2409.07849).
Used by content/extragalactic-astronomy/groups-and-clusters/galaxy-cluster-masses.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY

d = Diagram(760, 330)


def panel(x0, w, lo, hi, ticks, rows, title, xlabel, ref=None):
    px = lambda v: x0 + (v - lo) / (hi - lo) * w
    top, base = 62, 270
    d.text(x0 - 118, 22, title, bold=True, anchor="start", size=14)
    d.line([(x0, base), (x0 + w, base)])
    for t in ticks:
        d.line([(px(t), base), (px(t), base + 5)])
        d.text(px(t), base + 17, f"{t:g}", size=12)
    d.text(x0 + w / 2, base + 40, xlabel, size=13)
    if ref:
        d.line([(px(ref), top - 14), (px(ref), base)], color=GREY, dash="5 4")
    step = (base - top) / len(rows)
    for i, (name, v, up, dn, col, square) in enumerate(rows):
        y = top + step * (i + 0.5)
        d.text(x0 - 10, y, name, size=13, anchor="end")
        d.line([(px(v - dn), y), (px(v + up), y)], color=col, lw=2)
        for e in (v - dn, v + up):
            d.line([(px(e), y - 5), (px(e), y + 5)], color=col, lw=2)
        if square:
            d.box(px(v) - 5, y - 5, 10, 10, fill=col, stroke=col)
        else:
            d.node(px(v), y, r=5, fill=col, stroke=col)


panel(130, 220, 0, 25, [0, 5, 10, 15, 20, 25], [
    ("Caustic", 11.5, 2.8, 2.8, BLUE, False),
    ("Virial", 15.9, 2.3, 2.1, BLUE, False),
    ("Jeans", 16.4, 3.2, 2.7, BLUE, False),
    ("Lensing", 17.99, 2.56, 2.18, RED, True),
], "(a) Bullet Cluster, total mass", "M200 in 10¹⁴ solar masses")
panel(520, 210, 0.6, 1.1, [0.6, 0.7, 0.8, 0.9, 1.0, 1.1], [
    ("Eckert 2016", 0.72, 0.08, 0.08, INK, False),
    ("Smith 2016", 0.95, 0.05, 0.05, INK, False),
    ("Herbonnet 2020", 0.84, 0.04, 0.04, INK, False),
    ("Lovisari 2020", 0.74, 0.06, 0.06, INK, False),
    ("Wicker 2023", 0.84, 0.095, 0.095, INK, False),
], "(b) X-ray against lensing, five samples", "hydrostatic mass / weak-lensing mass", ref=1.0)
d.save(__file__)
