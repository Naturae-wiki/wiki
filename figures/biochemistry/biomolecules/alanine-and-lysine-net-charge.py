"""Mean net charge of free alanine and lysine against pH, with the isoelectric points marked.

Computed with the Henderson-Hasselbalch fractions of each group (independent groups).
Used by content/biochemistry/biomolecules/amino-acids.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

ALA = ([2.34], [9.69])           # pKa of acidic groups, pKa of cationic groups
LYS = ([2.18], [8.95, 10.53])


def charge(ph, groups):
    acids, cations = groups
    return (sum(1 / (1 + 10 ** (ph - k)) for k in cations)
            - sum(1 / (1 + 10 ** (k - ph)) for k in acids))


def isoelectric(groups):
    lo, hi = 0.0, 14.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if charge(mid, groups) > 0 else (lo, mid)
    return lo


X = lambda ph: 80 + ph * 38
Y = lambda q: 200 - q * 70

fig = Svg(660, 350)
fig.rect(X(0), Y(2.2), X(14) - X(0), Y(-1.2) - Y(2.2), width=1.2)
for q in (-1, 0, 1, 2):
    fig.line(X(0) - 5, Y(q), X(0), Y(q), width=1.2)
    fig.text(X(0) - 10, Y(q) + 5, f"{'+' if q > 0 else '−' if q < 0 else ''}{abs(q)}", anchor="end")
fig.line(X(0), Y(0), X(14), Y(0), width=1, dash="2 4")
for ph in range(0, 15, 2):
    fig.line(X(ph), Y(-1.2), X(ph), Y(-1.2) + 5, width=1.2)
    fig.text(X(ph), Y(-1.2) + 20, str(ph))
fig.text(X(7), 330, "pH")
fig.text(X(0), 32, "mean net charge / e", anchor="start")
for groups, color, dash in ((ALA, BLUE, None), (LYS, RED, "8 4")):
    fig.path([(X(i * 0.175), Y(charge(i * 0.175, groups))) for i in range(81)], color, 2.4, dash)
    fig.circle(X(isoelectric(groups)), Y(0), 5, fill=color, stroke=INK)
fig.text(X(5.0), Y(1) - 10, "lysine", color=RED, weight="bold")
fig.text(X(4.2), Y(0) - 10, "alanine", color=BLUE, weight="bold")
fig.text(X(6.0), Y(0) + 24, f"pI = {isoelectric(ALA):.2f}", color=BLUE)
fig.text(X(10.1), Y(0) - 14, f"pI = {isoelectric(LYS):.2f}", color=RED, anchor="start")
fig.save(__file__)
print(isoelectric(ALA), isoelectric(LYS), charge(7, ALA), charge(7, LYS), charge(12, LYS))
