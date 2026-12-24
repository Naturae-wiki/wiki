"""One filter of a convolutional network at work: a 6 by 6 image, the response of a vertical-edge
filter, the ReLU and 2 by 2 max pooling, with the receptive field of one pooled unit shaded.
Used in machine-learning/neural-networks/convolutional-neural-networks."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, GREY, INK, PALE, RED

X = [[0, 0, 1, 1, 0, 0]] * 3 + [[0, 0, 1, 1, 1, 1]] * 2 + [[0] * 6]
K = [[-1, 0, 1]] * 3
Y = [[sum(K[a][b] * X[i + a][j + b] for a in range(3) for b in range(3)) for j in range(4)] for i in range(4)]
R = [[max(v, 0) for v in row] for row in Y]
P = [[max(R[2 * i + a][2 * j + b] for a in (0, 1) for b in (0, 1)) for j in range(2)] for i in range(2)]

d = Diagram(800, 300)
S = 30


def grid(M, x, y, title, shape, shade=lambda i, j: False, thick=None):
    for i, row in enumerate(M):
        for j, v in enumerate(row):
            d.box(x + j * S, y + i * S, S, S, str(v).replace("-", "−"), stroke=GREY, lw=1,
                  fill=PALE["blue"] if shade(i, j) else "#ffffff")
    if thick:
        d.box(x, y, thick * S, thick * S, stroke=RED, lw=3)
    w = len(M[0]) * S
    d.text(x + w / 2, 26, title, size=15, bold=True)
    d.text(x + w / 2, 262, shape, size=13)


mid = 150
grid(X, 20, mid - 3 * S, "image x", "6 × 6", lambda i, j: i < 4 and j < 4, 3)
grid(Y, 330, mid - 2 * S, "responses z", "4 × 4", lambda i, j: i < 2 and j < 2, 1)
grid(R, 520, mid - 2 * S, "after ReLU", "4 × 4", lambda i, j: i < 2 and j < 2)
grid(P, 710, mid - S, "pooled", "2 × 2", lambda i, j: i + j == 0)
for i, row in enumerate(K):
    for j, v in enumerate(row):
        d.box(224 + j * 26, 60 + i * 26, 26, 26, str(v).replace("-", "−"), stroke=RED, lw=1, size=13)
d.text(263, 46, "filter k", size=13, color=RED)
for a, b in ((208, 322), (456, 512), (646, 702)):
    d.line([(a, mid + 12), (b, mid + 12)], arrow=True, color=INK, lw=2)
d.text(400, 288, "blue: everything that can influence the first pooled value; red outline: the window behind the first response",
       size=12, color=BLUE)
d.save(__file__)
