"""Scaled scores, attention weights with a causal mask, values and outputs for the three-token
example, computed here. Used in machine-learning/neural-networks/attention-and-transformers."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, INK, PALE

Q = [[0, 2, 0, 0], [2, 0, 0, 0], [0, 2, 2, 0]]
K = [[1, 0, 0, 1], [0, 1, 1, 0], [1, 1, 0, 0]]
V = [[1, 0], [0, 1], [1, 1]]
S = [[sum(a * b for a, b in zip(q, k)) / 2 for k in K] for q in Q]
A = []
for i, row in enumerate(S):
    e = [math.exp(s) if j <= i else 0 for j, s in enumerate(row)]
    A.append([x / sum(e) for x in e])
Y = [[sum(a * v[c] for a, v in zip(row, V)) for c in range(2)] for row in A]

d = Diagram(800, 290)
W, H, top = 60, 44, 100


def shade(a):
    c = [round(255 + (t - 255) * a) for t in (0x7f, 0xa9, 0xc7)]
    return "#%02x%02x%02x" % tuple(c)


def matrix(M, x, title, cols, fmt, fill):
    d.text(x + len(M[0]) * W / 2, 28, title, size=15, bold=True)
    for j, c in enumerate(cols):
        d.text(x + (j + .5) * W, 82, c, size=13)
    for i, row in enumerate(M):
        for j, v in enumerate(row):
            hid = fmt is None and j > i
            s = "0" if hid else (f"{v:.3f}" if fmt is None else fmt % v)
            d.box(x + j * W, top + i * H, W, H, s, stroke=GREY, lw=1, fill=fill(i, j, v), size=14)


for i in range(3):
    d.text(14, top + (i + .5) * H, f"query {i + 1}", size=13, anchor="start")
matrix(S, 70, "scaled scores", ["key 1", "key 2", "key 3"], "%g",
       lambda i, j, v: "#ffffff" if j <= i else PALE["grey"])
matrix(A, 330, "weights with mask", ["value 1", "value 2", "value 3"], None,
       lambda i, j, v: PALE["grey"] if j > i else shade(v))
matrix(Y, 640, "outputs", ["comp. 1", "comp. 2"], "%.3f", lambda i, j, v: "#ffffff")
y = top + 1.5 * H
d.line([(258, y), (322, y)], arrow=True, lw=2)
d.text(290, y - 16, "softmax", size=13)
d.line([(518, y), (632, y)], arrow=True, lw=2)
d.text(575, y - 16, "average", size=13)
d.text(575, y + 18, "the values", size=13)
d.text(400, 266, "grey cells: positions later than the query, hidden by the mask; darker blue: larger weight", size=13, color=INK)
d.save(__file__)
