"""Deterministic diffusion sampling when the data are the two numbers -1 and +1 with probabilities 1/4
and 3/4: paths of 16 equally likely noise values, computed with the exact denoiser and 200 steps.
Used in machine-learning/neural-networks/generative-models."""
import sys
from math import cos, log, pi, sin, tanh
from pathlib import Path
from statistics import NormalDist
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, INK, RED

T = 200


def path(x):
    pts = [(0, x)]
    for t in range(T, 0, -1):
        a, b = pi / 2 * t / T, pi / 2 * (t - 1) / T
        x0 = tanh(cos(a) * x / sin(a) ** 2 + log(3) / 2)
        e = (x - cos(a) * x0) / sin(a)
        x = cos(b) * x0 + sin(b) * e
        if t % 5 == 1:
            pts.append((1 - (t - 1) / T, x))
    return pts


d = Diagram(720, 400)
R = 2.2
ax = d.axes(90, 330, 440, 270, [(k / 4, f"{1 - k / 4:g}") for k in range(5)],
            [((v + R) / (2 * R), str(v).replace("-", "−")) for v in (-2, -1, 0, 1, 2)],
            "fraction t/T of the noising still to be undone", "value x")
up = 0
for i in range(16):
    p = path(NormalDist().inv_cdf((i + .5) / 16))
    plus = p[-1][1] > 0
    up += plus
    d.line([ax(u, (x + R) / (2 * R)) for u, x in p], color=BLUE if plus else RED, lw=1.6,
           dash=None if plus else "6 3")
d.text(540, ax(0, (1 + R) / (2 * R))[1] - 9, f"{up} of 16 paths end at +1", size=13, color=BLUE, anchor="start")
d.text(540, ax(0, (1 + R) / (2 * R))[1] + 9, "(solid)", size=13, color=BLUE, anchor="start")
d.text(540, ax(0, (-1 + R) / (2 * R))[1] - 9, f"{16 - up} of 16 end at −1", size=13, color=RED, anchor="start")
d.text(540, ax(0, (-1 + R) / (2 * R))[1] + 9, "(dashed)", size=13, color=RED, anchor="start")
d.text(90, 386, "pure noise", size=13, bold=True)
d.text(530, 386, "samples", size=13, bold=True)
d.save(__file__)
print(up)
