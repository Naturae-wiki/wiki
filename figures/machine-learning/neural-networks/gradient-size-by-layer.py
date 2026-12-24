"""Root mean square of the backpropagated error in each layer of random 20-layer networks of width 200,
relative to the last layer, for ReLU with weight variance c/n (c = 1, 2, 4) and sigmoid with 1/n.
Used by machine-learning/neural-networks/training-deep-networks."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, BLUE, GREEN, OCHRE

N, DEPTH = 200, 20


def sizes(gain, relu):
    rng = np.random.default_rng(0)
    a, W, slope = rng.standard_normal((N, 50)), [], []
    for _ in range(DEPTH):
        W.append(rng.standard_normal((N, N)) * np.sqrt(gain / N))
        z = W[-1] @ a
        a = np.maximum(z, 0) if relu else 1 / (1 + np.exp(-z))
        slope.append((z > 0) * 1.0 if relu else a * (1 - a))
    delta = rng.standard_normal((N, 50)) * slope[-1]
    out = [np.sqrt(np.mean(delta**2))]
    for l in reversed(range(DEPTH - 1)):
        delta = slope[l] * (W[l + 1].T @ delta)
        out.append(np.sqrt(np.mean(delta**2)))
    return np.array(out[::-1]) / out[0]


d = Diagram(720, 400)
LO, HI = -14, 4
X, Y, W_, H = 74, 350, 440, 310
sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
d.axes(X, Y, W_, H, [((k - 1) / 19, k) for k in (1, 5, 10, 15, 20)],
       [((e - LO) / (HI - LO), "10" + str(e).translate(sup) if e else "1") for e in range(LO, HI + 1, 2)],
       xlabel="layer")
d.text(12, 18, "size of the error, relative to layer 20", anchor="start", size=13)
at = lambda l, v: (X + (l - 1) / 19 * W_, Y - (np.log10(v) - LO) / (HI - LO) * H)
curves = [(4, True, RED, "8 4", "ReLU, variance 4/n"), (2, True, GREEN, None, "ReLU, variance 2/n"),
          (1, True, BLUE, "3 3", "ReLU, variance 1/n"), (1, False, OCHRE, "10 3 2 3", "sigmoid, variance 1/n")]
for i, (gain, relu, col, dash, name) in enumerate(curves):
    s = sizes(gain, relu)
    d.line([at(l + 1, v) for l, v in enumerate(s)], color=col, lw=2.5, dash=dash)
    y = 90 + 26 * i
    d.line([(536, y), (572, y)], color=col, lw=2.5, dash=dash)
    d.text(580, y, name, size=12, anchor="start")
d.save(__file__)
