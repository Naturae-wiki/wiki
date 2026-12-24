"""Top: the recurrent unit h = tanh(w h + u x) unrolled over the inputs 1, 0, 0, with the forward values
and the errors of backpropagation through time. Bottom: how a factor per step compounds over many steps.
Used in machine-learning/neural-networks/recurrent-neural-networks."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, GREEN, INK, OCHRE, PALE, RED

w, u, xs, y = 0.5, 1.0, [1, 0, 0], 1
h = [0.0]
for x in xs:
    h.append(math.tanh(w * h[-1] + u * x))
delta = [0.0] * 4
delta[3] = (h[3] - y) * (1 - h[3] ** 2)
for t in (2, 1):
    delta[t] = (1 - h[t] ** 2) * w * delta[t + 1]
m = lambda s: s.replace("-", "−")

d = Diagram(740, 580)
X = [90, 260, 430, 600]
for t in range(4):
    d.node(X[t], 110, f"{h[t]:.4f}" if t else "0", r=32, fill=PALE["blue"], size=14)
    d.text(X[t], 62, f"h{'₀₁₂₃'[t]}", size=15, bold=True)
    if t:
        d.edge((X[t - 1], 110), (X[t], 110), "w = 0.5", r=32, arrow=True)
        d.line([(X[t], 186), (X[t], 144)], arrow=True)
        d.text(X[t], 198, f"x{'₀₁₂₃'[t]} = {xs[t - 1]}", size=14)
        d.text(X[t] + 10, 166, "u = 1", size=13, anchor="start")
        d.text(X[t], 234, m(f"δ{'₀₁₂₃'[t]} = {delta[t]:.4f}"), size=14, color=RED, bold=True)
    if t > 1:
        d.line([(X[t] - 62, 234), (X[t - 1] + 62, 234)], color=RED, arrow=True, dash="5 4")
d.text(676, 110, "loss", size=14)
d.line([(632, 110), (656, 110)], arrow=True)
d.text(20, 24, "Forward (black, left to right) and backward (red, right to left)", size=15, anchor="start", bold=True)

d.text(20, 284, "A factor per step, compounded", size=15, anchor="start", bold=True)
lo, hi, N = -6, 3, 60
ax = d.axes(80, 530, 480, 200, [(k / N, k) for k in range(0, N + 1, 10)],
            [((e - lo) / (hi - lo), "1" if e == 0 else "10" + str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))) for e in range(-6, 4, 3)],
            "steps between the state and the error", "product of the factors")
keep = 1 / (1 + math.exp(-5))
for f, col, dash, name in ((1.1, OCHRE, "8 4", "1.1"), (keep, GREEN, None, f"{keep:.4f} (forget gate)"),
                           (0.9, BLUE, "3 3", "0.9"), (0.5, RED, "10 3 2 3", "0.5")):
    e = math.log10(f)
    k = min(N, lo / e) if f < 1 else N
    d.line([ax(0, -lo / (hi - lo)), ax(k / N, (k * e - lo) / (hi - lo))], color=col, lw=2.5, dash=dash)
    p = ax(k / N, (k * e - lo) / (hi - lo))
    d.text(p[0] + 8, p[1] - (12 if f == 0.5 else 0), name, size=13, color=col, anchor="start")
d.save(__file__)
print(h, delta, [delta[t] * h[t - 1] for t in (1, 2, 3)], sum(delta[t] * h[t - 1] for t in (1, 2, 3)), keep, keep ** 50, .9 ** 50, .5 ** 50, 1.1 ** 50)
