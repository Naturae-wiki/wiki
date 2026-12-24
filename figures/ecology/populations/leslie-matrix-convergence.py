"""Left: numbers in log scale projected by a Leslie matrix from two starts; right: stable age distribution.

The matrix is the invented five-class one of the page. Both starts have 100 females; the lines become parallel
with slope ln(lambda), and the age classes settle to the leading eigenvector (power iteration).
Used by content/ecology/populations/age-structured-populations.md.
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

F = [0.45, 0.9, 1.125, 0.9, 0.45]
S = [0.6, 0.55, 45 / 99, 0.2]


def step(n):
    return [sum(f * a for f, a in zip(F, n))] + [s * a for s, a in zip(S, n)]


fig = Svg(660, 340, font=14)
x0, y0, w, h = 62, 280, 270, 210
fig.text(x0 + w / 2, 24, "Total number of females", weight="bold")
fig.text(x0 - 40, 50, "number (log scale)", size=13, anchor="start")
fig.line(x0, y0, x0 + w, y0)
fig.line(x0, y0, x0, y0 - h)
Y = lambda n: y0 - (log10(n) - 1) / 2 * h
for v in (10, 100, 1000):
    fig.line(x0 - 4, Y(v), x0, Y(v))
    fig.text(x0 - 8, Y(v) + 5, str(v), size=13, anchor="end")
X = lambda t: x0 + t * w / 10.5
for t in range(0, 11, 2):
    fig.line(X(t), y0, X(t), y0 + 4)
    fig.text(X(t), y0 + 19, str(t), size=13)
fig.text(x0 + w / 2, y0 + 42, "time (years)", size=13)
for start, col, dash in (([100, 0, 0, 0, 0], BLUE, None), ([0, 0, 0, 0, 100], RED, "7 4")):
    n, pts = start, []
    for t in range(11):
        pts.append((X(t), Y(sum(n))))
        n = step(n)
    fig.path(pts, col, 2.2, dash)
    for p in pts:
        fig.circle(*p, 3, fill=col, stroke=col)
fig.text(X(3.1), Y(420), "all aged 1", color=BLUE)
fig.text(X(6.6), Y(52), "all aged 5", color=RED)

n = [1, 1, 1, 1, 1]
for _ in range(200):
    n = step(n)
    tot = sum(n)
    n = [a / tot for a in n]
x0, w = 420, 220
fig.text(x0 + w / 2, 24, "Stable age distribution", weight="bold")
fig.text(x0 - 40, 50, "fraction of females", size=13, anchor="start")
fig.line(x0, y0, x0 + w, y0)
fig.line(x0, y0, x0, y0 - h)
for v in (0, 0.2, 0.4, 0.6):
    y = y0 - v / 0.6 * h
    fig.line(x0 - 4, y, x0, y)
    fig.text(x0 - 8, y + 5, f"{v:g}", size=13, anchor="end")
for i, a in enumerate(n):
    x = x0 + 26 + 43 * i
    fig.rect(x - 14, y0 - a / 0.6 * h, 28, a / 0.6 * h, fill="#d9c08f", stroke=OCHRE)
    fig.text(x, y0 - a / 0.6 * h - 6, f"{a:.3f}", size=13)
    fig.text(x, y0 + 19, str(i + 1), size=13)
fig.text(x0 + w / 2, y0 + 42, "age class (years)", size=13)
fig.save(__file__)
