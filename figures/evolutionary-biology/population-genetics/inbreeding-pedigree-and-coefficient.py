"""Left: pedigree of a child of first cousins with the two loops through the common ancestors.
Right: inbreeding coefficient F over the generations under selfing, F' = (1 + F)/2, and under
brother-sister mating, F'' = (1 + 2F' + F)/4.
Used by evolutionary-biology/population-genetics/inbreeding."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 350)
fig.text(155, 24, "Child of first cousins", 14, weight="bold")
P = {"A": (115, 70), "B": (195, 70), "C": (90, 155), "D": (220, 155), "E": (90, 240), "G": (220, 240), "I": (155, 315)}
EDGES = [("A", "C"), ("B", "C"), ("A", "D"), ("B", "D"), ("C", "E"), ("D", "G"), ("E", "I"), ("G", "I")]


def edge(a, b, col=INK, width=1.6, dash=None):
    (x1, y1), (x2, y2) = P[a], P[b]
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    fig.arrow(x1 + 18 * ux, y1 + 18 * uy, x2 - 19 * ux, y2 - 19 * uy, col, width, dash)


for a, b in EDGES:
    thick = (a, b) not in (("B", "C"), ("B", "D"))
    edge(a, b, RED if thick else INK, width=2.6 if thick else 1.4, dash=None if thick else "4 4")
for name, (x, y) in P.items():
    fig.circle(x, y, 16, "#fbf8f2", RED if name in "ACDEG" else INK, 1.8)
    fig.text(x, y + 5, name, 14)
fig.text(20, 74, "ancestors", 13, anchor="start")
fig.text(16, 159, "siblings", 13, anchor="start")
fig.text(16, 244, "cousins", 13, anchor="start")
fig.text(183, 320, "F = 1/16", 13, anchor="start")

X = lambda t: 365 + 26 * t
Y = lambda f: 285 - 220 * f
fig.text(495, 24, "Repeated close mating", 14, weight="bold")
fig.line(365, 60, 365, 285)
fig.line(365, 285, 632, 285)
for t in range(0, 11, 2):
    fig.line(X(t), 285, X(t), 290)
    fig.text(X(t), 305, str(t), 13)
for f in (0, 0.25, 0.5, 0.75, 1):
    fig.line(360, Y(f), 365, Y(f))
    fig.text(355, Y(f) + 4, f"{f:g}", 13, anchor="end")
fig.text(495, 329, "generations", 13)
fig.text(345, 46, "F", 13, italic=True)
selfing, sibs = [0.0], [0.0, 0.25]
for _ in range(10):
    selfing.append((1 + selfing[-1]) / 2)
for _ in range(9):
    sibs.append((1 + 2 * sibs[-1] + sibs[-2]) / 4)
fig.path([(X(t), Y(f)) for t, f in enumerate(selfing)], BLUE, 2)
fig.path([(X(t), Y(f)) for t, f in enumerate(sibs)], GREEN, 2, "6 4")
for t in range(11):
    fig.circle(X(t), Y(selfing[t]), 4, BLUE, BLUE)
    if t:
        fig.rect(X(t) - 4, Y(sibs[t]) - 4, 8, 8, "#fbf8f2", GREEN)
fig.text(X(1.2), Y(0.93), "selfing", 13, BLUE, "middle")
fig.text(X(5.2), Y(0.45), "brother\u2013sister mating", 13, GREEN, "start")
fig.save(__file__)
