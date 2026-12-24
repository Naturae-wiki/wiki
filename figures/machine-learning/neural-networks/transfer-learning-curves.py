"""Average excess error of a 20-weight linear model trained on n target examples with a penalty on the
distance from its starting weights: zero, a related source task, an unrelated source task.
Used by machine-learning/neural-networks/transfer-learning."""
import math
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, RED, GREEN

rng = np.random.default_rng(0)
dim, ns, runs = 20, [0, 2, 5, 10, 15, 20, 30, 40, 60, 80], 2000
PENALTY = 5.0
err = np.zeros((3, len(ns)))
for _ in range(runs):
    unit = lambda: (lambda v: v / np.linalg.norm(v))(rng.normal(size=dim))
    target = unit()
    starts = [np.zeros(dim), target + 0.4 * unit(), unit()]
    X, noise = rng.normal(size=(max(ns), dim)), 0.5 * rng.normal(size=max(ns))
    for j, n in enumerate(ns):
        A, y = X[:n], (X @ target + noise)[:n]
        for i, w0 in enumerate(starts):
            w = w0 + np.linalg.solve(A.T @ A + PENALTY * np.eye(dim), A.T @ (y - A @ w0))
            err[i, j] += ((w - target) ** 2).sum() / runs
if __name__ == "__main__":
    print(ns); print(err.round(3))
d = Diagram(700, 330)
at = d.axes(70, 275, 400, 225, [(n / 80, n) for n in (0, 20, 40, 60, 80)], [(v / 2, v) for v in (0, .5, 1, 1.5, 2)],
            "target examples used for training", "excess error")
for row, col, dash, name in zip(err, (BLUE, GREEN, RED), (None, None, "6 4"), ("from zero", "related source", "unrelated source")):
    d.line([at(n / 80, e / 2) for n, e in zip(ns, row)], color=col, lw=2.4, dash=dash)
    for n, e in zip(ns, row):
        x, y = at(n / 80, e / 2)
        if name == "from zero": d.node(x, y, r=4, fill=col, stroke=col)
        elif name == "related source": d.box(x - 4, y - 4, 8, 8, fill=col, stroke=col)
        else: d.node(x, y, r=4, fill="#ffffff", stroke=col)
for i, (name, col, dash) in enumerate((("start at an unrelated source", RED, "6 4"), ("start at zero", BLUE, None), ("start at a related source", GREEN, None))):
    y = 80 + 28 * i
    d.line([(478, y), (508, y)], color=col, lw=2.4, dash=dash)
    if i == 2: d.box(489, y - 4, 8, 8, fill=col, stroke=col)
    else: d.node(493, y, r=4, fill="#ffffff" if i == 0 else col, stroke=col)
    d.text(515, y, name, size=13, anchor="start")
d.save(__file__)
