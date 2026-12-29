"""Seed capsules per plant against the fraction of plants attacked, for tobacco lines with much and
little proteinase inhibitor. Means read from Zavala and Baldwin 2004 (Utah and Arizona lines).
Used by ecology/species-interactions/herbivory-and-plant-defences."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

# (title, defended: unattacked, attacked), (undefended: unattacked, attacked)
PAIRS = [("Utah plants", (33, 15), (44, 4)), ("Arizona plants", (35, 23), (49, 17))]
fig = Svg(660, 370, font=13)
for k, (title, d, n) in enumerate(PAIRS):
    x0 = 62 + 318 * k
    X = lambda p: x0 + 250 * p
    Y = lambda w: 310 - 5 * w
    c, b = n[0] - d[0], d[1] - n[1]
    ps = c / (c + b)
    ws = d[0] + (d[1] - d[0]) * ps
    fig.text(x0 + 125, 24, title, 15, weight="bold")
    fig.line(x0, 310, x0 + 250, 310)
    fig.line(x0, 310, x0, 50)
    for w in range(0, 51, 10):
        fig.line(x0 - 5, Y(w), x0, Y(w))
        fig.text(x0 - 9, Y(w) + 4, str(w), anchor="end")
    for p in (0, 0.25, 0.5, 0.75, 1):
        fig.line(X(p), 310, X(p), 315)
        fig.text(X(p), 331, f"{p:g}")
    fig.text(x0 + 125, 356, "fraction of plants attacked, p")
    fig.line(X(ps), Y(ws), X(ps), 310, "#777777", 1.2, "3 4")
    fig.line(X(0), Y(n[0]), X(1), Y(n[1]), RED, 2.4, "8 5")
    fig.line(X(0), Y(d[0]), X(1), Y(d[1]), BLUE, 2.4)
    for p, w, col in ((0, d[0], BLUE), (1, d[1], BLUE)):
        fig.circle(X(p), Y(w), 4.5, fill=col, stroke=col)
    for p, w in ((0, n[0]), (1, n[1])):
        fig.rect(X(p) - 4, Y(w) - 4, 8, 8, fill="#ffffff", stroke=RED, width=2)
    fig.circle(X(ps), Y(ws), 4, fill=INK)
    fig.text(X(ps) - 8, 298, f"p* = {ps:.2f}", anchor="end", weight="bold")
    fig.text(X(0.22), Y(n[0] + (n[1] - n[0]) * 0.22) - 14, "little or no inhibitor", color=RED, anchor="start")
    fig.text(X(0.04), Y(d[0]) + 50, "with inhibitor", color=BLUE, anchor="start")
    print(title, "cost", c, "benefit", b, "p*", ps, "capsules there", ws)
fig.text(8, 42, "seed capsules per plant", anchor="start")
fig.save(__file__)
c = b = 11
print("induced beats always-on below p =", c / (c + 2))
print([(p, 33 - 18 * p, 44 - 40 * p, 44 - 31 * p) for p in (0.2, 0.5, 0.8, 0.9)])
