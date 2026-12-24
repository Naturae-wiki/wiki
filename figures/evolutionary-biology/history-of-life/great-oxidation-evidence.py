"""Estimated atmospheric oxygen through time (log scale) with the rock evidence below on the same time axis.

Used by content/evolutionary-biology/history-of-life/great-oxidation-event.md. The boxes are approximate
ranges, not measurements; every position is computed from an age in Ga and a percentage of today's O2.
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 520, font=13)
X0, X1, Y0, Y1 = 150, 640, 40, 250


def x(ga):
    return X0 + (X1 - X0) * (4 - ga) / 4


def y(pct):
    return Y1 - (Y1 - Y0) * (log10(pct) + 7) / 10   # 1e-7 to 1e3 per cent


fig.text(14, 22, "Oxygen in the air, % of today's level (log scale)", 14, anchor="start", weight="bold")
fig.rect(x(2.46), Y0, x(2.06) - x(2.46), 442 - Y0, fill="#f3e3c3", stroke="none")
for e, lab in ((2, "100"), (0, "1"), (-2, "0.01"), (-3, "0.001"), (-6, "10^{-6}")):
    fig.line(X0, y(10 ** e), X0 - 5, y(10 ** e))
    fig.text(X0 - 9, y(10 ** e) + 5, lab, anchor="end")
fig.rect(X0, Y0, X1 - X0, Y1 - Y0)
for a, b, lo, hi in ((4, 2.45, 1e-7, 1e-3), (2.33, 0.7, 1e-2, 10), (0.5, 0, 20, 160)):
    fig.rect(x(a), y(hi), x(b) - x(a), y(lo) - y(hi), fill="#c9dbe8", stroke=BLUE)
fig.line(X0, y(1e-3), X1, y(1e-3), color=RED, dash="6 4")
fig.text(x(0.03), y(1e-3) + 17, "sulfur anomaly needs less than this", color=RED, anchor="end")
fig.text((x(4) + x(2.45)) / 2, y(1e-5) + 5, "trace")
fig.text((x(2.33) + x(0.7)) / 2, y(0.3) + 4, "low, uncertain")
fig.text(x(2.26), Y0 + 17, "GOE", weight="bold")

fig.text(14, 278, "Evidence", 14, anchor="start", weight="bold")
ROWS = [("Sulfur anomaly", 3.8, 2.33, RED), ("Detrital pyrite, UO_2", 3.5, 2.3, INK),
        ("Banded iron", 3.8, 1.85, OCHRE), ("Red beds", 2.3, 0, RED),
        ("Huronian ice ages", 2.45, 2.22, BLUE)]
for i, (name, a, b, col) in enumerate(ROWS):
    yy = 304 + 30 * i
    fig.text(X0 - 9, yy + 5, name, anchor="end")
    fig.rect(x(a), yy - 7, x(b) - x(a), 14, fill=col, stroke=col)
fig.line(X0, 442, X1, 442)
for g in range(5):
    fig.line(x(g), 442, x(g), 448)
    fig.text(x(g), 464, str(g))
fig.text((X0 + X1) / 2, 486, "age (Ga, billions of years before present)")
fig.text((X0 + X1) / 2, 508, "bars: main interval of each rock type; ends are approximate")
fig.save(__file__)
