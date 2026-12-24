"""Barriers acting in sequence, and the growth of gene incompatibilities with divergence.

Left: share of the potential exchange that is left after each of five barriers (illustrative strengths).
Right: expected number of incompatible pairs, p K(K-1)/2 with p = 1e-4, against K substitutions,
with a straight line through the same value at K = 100 for comparison.
Used by content/evolutionary-biology/speciation-and-phylogeny/reproductive-isolation.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

BARRIERS = [("habitat", 0.6), ("season", 0.5), ("pollinator", 0.7), ("pollen on stigma", 0.3), ("hybrid sterility", 0.4)]
P = 1e-4

fig = Svg(660, 390, font=13)
fig.text(15, 24, "Exchange left after each barrier", anchor="start", weight="bold")
left, full = 1.0, 160
rows = [("no barrier", None)] + BARRIERS
for i, (name, b) in enumerate(rows):
    y = 48 + 46 * i + (18 if i > 4 else 0)
    before = left
    left *= 1 - (b or 0)
    fig.rect(125, y, full * left, 24, fill=BLUE, stroke=BLUE, width=1)
    if b:
        fig.rect(125 + full * left, y, full * (before - left), 24, stroke=INK, width=1)
    fig.text(117, y + 17, name, anchor="end")
    x = 125 + full * before + 8
    fig.text(x, y + 17, f"{100 * left:.3g}%", anchor="start")
y = 48 + 46 * 4 + 24
fig.line(15, y + 16.5, 300, y + 16.5, width=1, dash="5 4")
fig.text(300, y + 10, "before fertilisation", anchor="end", color=RED)
fig.text(300, y + 33, "after", anchor="end", color=RED)
fig.text(15, 365, "blue: left; empty: stopped by this barrier", anchor="start")

X = lambda k: 385 + 1.25 * k
Y = lambda v: 310 - 120 * v
fig.text(345, 24, "Expected incompatible pairs", anchor="start", weight="bold")
fig.line(X(0), Y(0), X(200), Y(0))
fig.line(X(0), Y(0), X(0), Y(2.1))
for v in (0, 0.5, 1, 1.5, 2):
    fig.line(X(0) - 5, Y(v), X(0), Y(v))
    fig.text(X(0) - 9, Y(v) + 4, f"{v:g}", anchor="end")
for k in (0, 50, 100, 150, 200):
    fig.line(X(k), Y(0), X(k), Y(0) + 5)
    fig.text(X(k), Y(0) + 20, str(k))
fig.path([(X(k), Y(P * k * (k - 1) / 2)) for k in range(1, 201, 3)] + [(X(200), Y(P * 19900))], RED, 2.4)
fig.line(X(0), Y(0), X(200), Y(2 * P * 4950), BLUE, 2, "7 4")
fig.circle(X(100), Y(P * 4950), 4, fill=INK)
fig.circle(X(200), Y(P * 19900), 4, fill=INK)
fig.text(X(100) - 4, Y(P * 4950) - 12, "0.50", anchor="end")
fig.text(X(200) - 10, Y(P * 19900) + 2, "1.99", anchor="end")
fig.text(X(135), Y(1.3), "pairs", color=RED, anchor="end")
fig.text(X(200), Y(0.62), "straight line", color=BLUE, anchor="end")
fig.text(X(100), 365, "substitutions K separating the two")
fig.save(__file__)
