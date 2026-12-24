"""Rotation of a triangle by 90 degrees about its corner in three matrix steps.
Used by content/computer-graphics/rendering/geometric-transformations-in-graphics.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def move(tx, ty):
    return [[1, 0, tx], [0, 1, ty], [0, 0, 1]]


turn = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]
pts = [[2, 4, 4], [1, 1, 2], [1, 1, 1]]
a = mul(move(-2, -1), pts)
b = mul(turn, a)
c = mul(move(2, 1), b)
U = 30
d = Diagram(800, 240)
for k, (p, title) in enumerate([(pts, "original"), (a, "1. move by (−2, −1)"), (b, "2. rotate by 90°"), (c, "3. move by (2, 1)")]):
    ox, oy = 45 + k * 195, 190
    P = lambda x, y: (ox + U * x, oy - U * y)
    d.text(ox + 55, 24, title, bold=True)
    for i in range(-1, 5):
        d.line([P(i, -1), P(i, 4)], color=PALE["grey"], lw=1)
    for j in range(-1, 5):
        d.line([P(-1, j), P(4, j)], color=PALE["grey"], lw=1)
    d.line([P(-1, 0), P(4.3, 0)], arrow=True, lw=1.2)
    d.line([P(0, -1), P(0, 4.4)], arrow=True, lw=1.2)
    q = [P(p[0][i], p[1][i]) for i in range(3)]
    d.line(q + [q[0]], color=BLUE, lw=3)
    d.node(*q[0], r=5, fill=RED, stroke=RED)
    d.text(q[0][0] + 5, q[0][1] + 15, f"P ({p[0][0]}, {p[1][0]})", size=13, color=RED, anchor="start")
d.save(__file__)
