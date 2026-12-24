"""(a) Exact squared bias, variance and expected test error of polynomial least squares, by degree, for 12 equally
spaced points of sin(2 pi x) with noise of standard deviation 0.3; (b) one such data set with its fits of degree
1, 3 and 9. Used by content/machine-learning/learning-foundations/overfitting-and-regularisation.md"""
import numpy as np
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

f = lambda x: np.sin(2 * np.pi * x)
x, grid, s = np.linspace(0, 1, 12), np.linspace(0, 1, 101), 0.3
d = Diagram(760, 400)
d.text(20, 20, "(a) Error averaged over training sets", anchor="start", bold=True)
at = d.axes(60, 340, 290, 260, [((k - 1) / 8, k) for k in range(1, 10)], [(v / .4, f"{v:.1f}") for v in (0, .1, .2, .3, .4)],
            "degree of the polynomial", "mean squared error")
bias, var, train = [], [], []
for k in range(1, 10):
    A, B = np.vander(x, k + 1), np.vander(grid, k + 1)
    M = B @ np.linalg.pinv(A)
    bias.append(np.mean((M @ f(x) - f(grid)) ** 2))
    var.append(s**2 * np.mean(np.sum(M**2, axis=1)))
    train.append(np.mean((A @ np.linalg.pinv(A) @ f(x) - f(x)) ** 2) + s**2 * (12 - k - 1) / 12)
total = [b + v + s**2 for b, v in zip(bias, var)]
for ys, col, dash in ((bias, RED, "7 4"), (var, OCHRE, "2 3"), (total, INK, None), (train, BLUE, "10 3 2 3")):
    d.line([at(i / 8, v / .4) for i, v in enumerate(ys)], color=col, lw=2.5, dash=dash)
for u, v, t, c in ((.42, .47, "test error", INK), (.02, .63, "bias²", RED), (.48, .20, "variance", OCHRE), (.17, .90, "training error", BLUE)):
    d.text(*at(u, v), t, color=c, anchor="start", size=13)
d.text(400, 20, "(b) One training set", anchor="start", bold=True)
at2 = d.axes(430, 340, 300, 260, [(v / 4, f"{v / 4:g}") for v in range(5)], [((v + 2) / 4, str(v).replace("-", "−")) for v in range(-2, 3)], "x", "y")
y = f(x) + s * np.random.default_rng(1).normal(size=12)
for k, col, dash, lw in ((1, RED, "7 4", 2), (3, INK, None, 2.5), (9, OCHRE, "2 3", 2.5)):
    p = np.polyfit(x, y, k)
    d.line([at2(u, (np.polyval(p, u) + 2) / 4) for u in np.linspace(0, 1, 121)], color=col, lw=lw, dash=dash)
for u, v in zip(x, y):
    d.node(*at2(u, (v + 2) / 4), r=4, fill=BLUE)
for i, (t, c, dash) in enumerate((("degree 1", RED, "7 4"), ("degree 3", INK, None), ("degree 9", OCHRE, "2 3"))):
    d.line([(600, 84 + 20 * i), (640, 84 + 20 * i)], color=c, lw=2.5, dash=dash)
    d.text(650, 84 + 20 * i, t, color=c, anchor="start", size=13)
d.save(__file__)
print([round(v, 4) for v in bias], [round(v, 4) for v in var], [round(v, 4) for v in total], [round(v, 4) for v in train], sep="\n")
