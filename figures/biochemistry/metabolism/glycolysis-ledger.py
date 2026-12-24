"""The ten steps of glycolysis in two rows with the running balance of ATP and NADH per glucose.

The balances are summed from the change at each step. Used by content/biochemistry/metabolism/glycolysis.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

# (enzyme number, change of ATP per glucose, change of NADH per glucose)
STEPS = [(1, -1, 0), (2, 0, 0), (3, -1, 0), (4, 0, 0), (5, 0, 0),
         (6, 0, 2), (7, 2, 0), (8, 0, 0), (9, 0, 0), (10, 2, 0)]
fig = Svg(660, 372, font=13)
X0, DX, Y0, DY = 78, 54, 160, 30
Y = lambda n: Y0 - DY * n
for n in range(-2, 3):
    fig.line(X0, Y(n), X0 + 10 * DX, Y(n), "#cfc8bc", 1)
    fig.text(X0 - 10, Y(n) + 5, f"{n:+d}".replace("-", "−") if n else "0", 13, anchor="end")
fig.text(12, 26, "Net number per glucose", 13, anchor="start", weight="bold")
fig.line(X0 + 3.5 * DX, 40, X0 + 3.5 * DX, 236, INK, 1.2, dash="3 4")
fig.text(X0 + 1.75 * DX, 52, "one six-carbon chain", 13)
fig.text(X0 + 6.75 * DX, 52, "two three-carbon chains", 13)
for col, k, dash in ((BLUE, 1, None), (GREEN, 2, "7 4")):
    total, pts = 0, [(X0, Y(0))]
    off = 0 if k == 1 else -3
    pts = [(X0, Y(0) + off)]
    for i, s in enumerate(STEPS):
        total += s[k]
        pts += [(X0 + (i + 0.5) * DX, pts[-1][1]), (X0 + (i + 0.5) * DX, Y(total) + off)]
    pts.append((X0 + 10 * DX, pts[-1][1]))
    fig.path(pts, col, 2.4, dash)
fig.text(X0 + 5.5 * DX, Y(-2) - 8, "ATP", 14, BLUE, weight="bold")
fig.text(X0 + 7.7 * DX, Y(2) + 18, "NADH", 14, GREEN, weight="bold")
for i, s in enumerate(STEPS):
    x = X0 + (i + 0.5) * DX
    one_way = s[0] in (1, 3, 10)
    fig.circle(x, 258, 13, fill="#f3ddd2" if one_way else "none", stroke=RED if one_way else INK, width=2.6 if one_way else 1.3)
    fig.text(x, 263, str(s[0]), 13, weight="bold" if one_way else None)
fig.text(X0 - 10, 263, "step", 13, anchor="end")
fig.text(X0, 302, "Steps 1 to 5: ATP is spent and the chain is cut", 13, anchor="start")
fig.text(X0, 324, "Steps 6 to 10: oxidation, then four ATP are made", 13, anchor="start")
fig.text(X0, 346, "Thick filled circles (1, 3, 10): practically one-way steps, the points of control", 13, RED, anchor="start")
fig.save(__file__)
