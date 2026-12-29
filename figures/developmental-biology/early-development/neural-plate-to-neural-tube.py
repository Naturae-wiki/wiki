"""Four cross-sections of primary neurulation. The neural plate is a sheet of fixed width bent at a median
hinge and at two dorsolateral hinges one third of the way in from the edges; the gap between the edges is
computed from the angles. Used by developmental-biology/early-development/neurulation.
"""
import sys
from math import acos, cos, degrees, pi, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

L, F = 84, 1 / 3                      # half width of the plate in px, outer fraction beyond the lateral hinge


def fold(alpha, delta):
    """Right half of the plate: points from the midline, y upward."""
    a, b = radians(alpha), radians(alpha + delta)
    p = [(0, 0), ((1 - F) * L * cos(a), (1 - F) * L * sin(a))]
    return p + [(p[1][0] + F * L * cos(b), p[1][1] + F * L * sin(b))]


close = degrees(acos(-2 * cos(radians(75)))) - 75   # extra bend that brings the edges together
print("lateral bend for closure:", round(close, 1))
fig = Svg(660, 400, font=13)


def stage(x0, y0, title, alpha, delta, note):
    half = fold(alpha, delta)
    tip = half[-1]
    fig.text(x0, y0 - 116, title, weight="bold", size=14)
    for s in (-1, 1):
        q = [(x0 + s * x, y0 - y) for x, y in half]
        # surface ectoderm runs from the edge down and away from the midline
        drop = min(tip[1], 36)
        wide = 52 if alpha < 60 else 34
        c = [(tip[0] + 6 + wide * t, tip[1] - drop * t ** 0.6) for t in [i / 12 for i in range(13)]]
        fig.path([(x0 + s * x, y0 - y) for x, y in c], color=GREEN, width=3, dash="5 3")
        if s == 1:
            fig.path([(2 * x0 - x, y) for x, y in q[::-1]] + q[1:], color=BLUE, width=9)
    for s in (-1, 1):
        q = [(x0 + s * x, y0 - y) for x, y in half]
        fig.circle(q[-1][0], q[-1][1], 5.5, fill=OCHRE, stroke=INK, width=1)
    fig.circle(x0, y0 + 19, 9, fill="#f1dcd6", stroke=RED, width=2)
    fig.text(x0, y0 + 48, note)
    return 2 * tip[0] / (2 * L)


W = "gap {:.0f}% of plate width"
g = [100 * 2 * fold(a, d)[-1][0] / (2 * L) for a, d in ((4, 0), (45, 0), (75, 20))]
print(g)
stage(165, 135, "1. Neural plate", 4, 0, W.format(g[0]))
stage(495, 135, "2. Folds rise at the median hinge", 45, 0, W.format(g[1]))
stage(165, 330, "3. Lateral hinges bend", 75, 20, W.format(g[2]))
# closed tube: perimeter equals the plate width
x0, y0, r = 495, 303, 2 * L / (2 * pi)
fig.text(x0, 214, "4. Closed tube", weight="bold", size=14)
fig.path([(x0 - 105 + 210 * i / 30, y0 - 45 + 26 * ((i - 15) / 15) ** 2) for i in range(31)], color=GREEN, width=3, dash="5 3")
fig.circle(x0, y0, r, stroke=BLUE, width=9)
for s in (-1, 1):
    for dx, dy in ((9, -37), (38, -24), (48, 0), (45, 25)):
        fig.circle(x0 + s * dx, y0 + dy, 4.5, fill=OCHRE, stroke=INK, width=1)
fig.circle(x0, y0 + 46, 9, fill="#f1dcd6", stroke=RED, width=2)
fig.text(x0, 378, "gap 0; crest cells leave")
# labels
fig.text(165, 108, "neural plate", color=BLUE)
fig.text(22, 74, "neural crest", anchor="start", color=OCHRE)
fig.arrow(66, 80, 79, 120, width=1.2, color=OCHRE)
fig.text(300, 74, "surface ectoderm", color=GREEN)
fig.arrow(288, 80, 278, 124, width=1.2, color=GREEN)
fig.text(272, 318, "lateral hinge", anchor="start")
fig.arrow(268, 312, 190, 281, width=1.2)
fig.text(272, 344, "median hinge", anchor="start")
fig.arrow(268, 339, 173, 331, width=1.2)
fig.text(22, 344, "notochord", anchor="start", color=RED)
fig.arrow(94, 341, 150, 347, width=1.2, color=RED)
fig.save(__file__)
