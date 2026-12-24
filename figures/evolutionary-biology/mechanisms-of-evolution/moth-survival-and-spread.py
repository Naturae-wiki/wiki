"""Survival of released peppered moths by year, and spread of a type with and without inheritance.

Used by evolutionary-biology/mechanisms-of-evolution/natural-selection.
Left: survival computed from the counts of Cook et al. (2012), doi:10.1098/rsbl.2011.1136 (CC BY 3.0).
Right: p -> p + h p (1 - p) (w1 - w2) / wbar, with w1/w2 = 1.2 and p = 0.1 at the start.
"""
import sys
from math import log
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import BLUE, INK, OCHRE, RED, Svg

YEARS = range(2002, 2008)
PALE, PALE_EATEN = [706, 731, 751, 763, 774, 797], [162, 204, 128, 166, 145, 158]
DARK, DARK_EATEN = [101, 82, 53, 58, 34, 14], [31, 24, 17, 18, 6, 4]
pale = [1 - e / n for e, n in zip(PALE_EATEN, PALE)]
dark = [1 - e / n for e, n in zip(DARK_EATEN, DARK)]
tot_pale, tot_dark = 1 - sum(PALE_EATEN) / sum(PALE), 1 - sum(DARK_EATEN) / sum(DARK)
print("pooled survival", tot_pale, tot_dark, "ratio", tot_dark / tot_pale)


def spread(h, p=0.1, ratio=1.2, n=60):
    out = [p]
    for _ in range(n):
        p += h * p * (1 - p) * (ratio - 1) / (p * ratio + 1 - p)
        out.append(p)
    return out


print("generations from 0.1 to 0.9:", log(81) / log(1.2), [round(v, 3) for v in spread(1)[23:26]])
print("h = 0.5 at 25, 60:", spread(0.5)[25], spread(0.5)[60])

fig = Svg(660, 340, font=13)
GRID = "#ddd6c9"
# left panel
X = [84 + 41 * i for i in range(6)]
fy = lambda s: 270 - (s - 0.6) / 0.3 * 210
fig.text(180, 24, "Measured: survival of one morning", size=14, weight="bold")
for s in (0.6, 0.7, 0.8, 0.9):
    fig.line(60, fy(s), 305, fy(s), color=GRID, width=1)
    fig.text(54, fy(s) + 4.5, f"{100 * s:.0f}%", anchor="end")
for i, year in enumerate(YEARS):
    fig.line(X[i], fy(pale[i]), X[i], fy(dark[i]), color="#a39b8d", width=1.4, dash="3 4")
    fig.circle(X[i], fy(pale[i]), 6, fill="#fbf8f2", stroke=OCHRE, width=2.5)
    fig.rect(X[i] - 5.5, fy(dark[i]) - 5.5, 11, 11, fill=INK)
    fig.text(X[i], 290, str(year))
fig.circle(88, 321, 6, fill="#fbf8f2", stroke=OCHRE, width=2.5)
fig.text(100, 325.5, "pale moths", anchor="start")
fig.rect(196, 315.5, 11, 11, fill=INK)
fig.text(214, 325.5, "dark moths", anchor="start")
# right panel
gx = lambda g: 392 + g / 60 * 246
gy = lambda p: 270 - p * 210
fig.text(510, 24, "Model: share of the favoured type", size=14, weight="bold")
for p in (0, 0.5, 1):
    fig.line(392, gy(p), 638, gy(p), color=GRID, width=1)
    fig.text(386, gy(p) + 4.5, f"{p:g}", anchor="end")
for g in (0, 20, 40, 60):
    fig.line(gx(g), 270, gx(g), 275)
    fig.text(gx(g), 290, str(g))
fig.text(515, 325.5, "generations")
for h, col, dash in ((1, BLUE, None), (0.5, RED, "8 5"), (0, INK, "2 5")):
    fig.path([(gx(g), gy(p)) for g, p in enumerate(spread(h))], color=col, width=2.4, dash=dash)
fig.text(gx(15), gy(0.68), "h = 1", color=BLUE, anchor="end", weight="bold")
fig.text(gx(41), gy(0.62), "h = 0.5", color=RED, anchor="start", weight="bold")
fig.text(gx(38), gy(0.14), "h = 0, no inheritance", anchor="middle", weight="bold")
fig.save(__file__)
