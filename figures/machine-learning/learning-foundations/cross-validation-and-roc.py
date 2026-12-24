"""(a) Leave-one-out cross-validation of the least-squares line through the origin on four points: the slope and the
error on the point left out; (b) ROC curve of ten scored examples, built one example at a time.
Used by content/machine-learning/learning-foundations/model-evaluation-and-cross-validation.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

X, Y = [1, 2, 3, 4], [2, 3, 5, 8]
d = Diagram(740, 390)
d.text(20, 20, "(a) Each point is held out once", anchor="start", bold=True)
for x, t in ((100, "points (x, y)"), (252, "slope"), (330, "squared")):
    d.text(x, 58, t, size=13)
d.text(330, 74, "error", size=13)
for i in range(4):
    y = 90 + 52 * i
    d.cells(20, y, [f"{a}, {b}" for a, b in zip(X, Y)], w=46, h=34, fills={i: PALE["ochre"]})
    w = sum(a * b for j, (a, b) in enumerate(zip(X, Y)) if j != i) / sum(a * a for j, a in enumerate(X) if j != i)
    d.text(252, y + 17, f"{w:.3f}")
    d.text(330, y + 17, f"{(Y[i] - w * X[i])**2:.3f}")
d.box(20, 312, 22, 18, fill=PALE["ochre"])
d.text(50, 321, "held out; the others give the slope", anchor="start", size=13)
data = [(.95, 1), (.9, 1), (.8, 0), (.7, 1), (.6, 1), (.55, 0), (.4, 0), (.3, 1), (.2, 0), (.1, 0)]
d.text(410, 20, "(b) ROC curve of ten scored examples", anchor="start", bold=True)
at = d.axes(450, 330, 260, 260, [(v / 5, f"{v / 5:g}") for v in range(6)], [(v / 5, f"{v / 5:g}") for v in range(6)],
            "false positive rate", "true positive rate")
pts, tp, fp = [(0, 0)], 0, 0
for s, l in data:
    tp, fp = tp + l, fp + 1 - l
    pts.append((fp / 5, tp / 5))
area = sum((b[0] - a[0]) * a[1] for a, b in zip(pts, pts[1:]))
d.line([at(0, 0), at(1, 1)], color=GREY, dash="5 4")
d.line([at(*p) for p in pts], color=BLUE, lw=2.5)
for p in pts:
    d.node(*at(*p), r=4, fill="#ffffff")
d.node(*at(.4, .8), r=6, fill=RED)
d.text(at(.24, 0)[0], at(0, .73)[1], "threshold 0.5", color=RED, anchor="start", size=13)
d.text(at(.60, 0)[0], at(0, .42)[1], "random scores", color=GREY, anchor="start", size=13)
d.text(at(.45, 0)[0], at(0, .15)[1], f"area under curve = {area:.2f}", color=BLUE, anchor="start", size=13)
d.save(__file__)
assert abs(area - .8) < 1e-9
