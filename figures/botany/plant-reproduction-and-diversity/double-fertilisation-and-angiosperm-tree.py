"""Left: embryo sac of the common type and the two fusions of double fertilisation, schematic. Right:
main branches of the flowering plants with rounded shares of the species.
Used by botany/plant-reproduction-and-diversity/angiosperms."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE


def oval(cx, cy, a, b):
    return [(cx + a * cos(2 * pi * k / 48), cy + b * sin(2 * pi * k / 48)) for k in range(48)]


fig = Svg(660, 400, font=13)
fig.text(150, 24, "Double fertilisation", 14, weight="bold")
cx = 88
fig.path(oval(cx, 200, 74, 142), INK, 2, fill="#d9b98c", close=True)
fig.path(oval(cx, 195, 50, 116), INK, 1.5, fill="#f7ecd3", close=True)
fig.rect(cx - 7, 305, 14, 42, fill="#ffffff", stroke="none")
for x in (cx - 24, cx, cx + 24):
    fig.circle(x, 112, 10, fill="#ffffff")
    fig.circle(x, 112, 3, fill=INK)
for x in (cx - 9, cx + 9):
    fig.circle(x, 188, 7, fill=BLUE)
for x in (cx - 26, cx + 26):
    fig.path(oval(x, 270, 11, 19), INK, 1.5, fill="#ffffff", close=True)
    fig.circle(x, 270, 3, fill=INK)
fig.path(oval(cx, 258, 13, 22), INK, 1.5, fill="#cfe3c8", close=True)
fig.circle(cx, 252, 6, fill=GREEN)
fig.path([(cx, 372), (cx, 292)], OCHRE, 7)
fig.circle(cx, 300, 3, fill=RED, stroke=RED)
fig.circle(cx, 314, 3, fill=RED, stroke=RED)
for y, x, a, b in ((112, cx + 35, "3 antipodal cells", None), (188, cx + 17, "2 polar nuclei (n+n)", "+ sperm (n) = 3n"),
                   (248, cx + 14, "egg (n) + sperm (n)", "= zygote (2n)"), (283, cx + 34, "2 synergids", None),
                   (314, cx + 5, "2 sperm in the tube", None), (340, cx + 8, "micropyle", None)):
    fig.line(x, y, 176, y, width=1)
    fig.text(180, y + 4, a, anchor="start")
    if b:
        fig.text(180, y + 20, b, anchor="start", weight="bold")
fig.line(326, 40, 326, 390, "#999999", 1)

fig.text(490, 24, "Main branches, share of species", 14, weight="bold")
tips = [("Amborellales", "one species, New Caledonia"), ("Nymphaeales", "water lilies"), ("Austrobaileyales", "star anise"),
        ("Magnoliids, Chloranthales: 2%", "magnolia, laurel, pepper"), ("Monocots: 23%", "grasses, orchids, palms"),
        ("Ceratophyllales", "submerged water plants"), ("Eudicots: 75%", "beans, roses, oaks, daisies")]
Y = [58 + 46 * k for k in range(7)]
node = [340, 364, 388, 412]
mid3 = (Y[3] + Y[6]) / 2
mid2 = (Y[2] + mid3) / 2
mid1 = (Y[1] + mid2) / 2
top = (Y[0] + mid1) / 2
fig.line(332, top, node[0], top, width=2)
for x, lo, hi in ((node[0], Y[0], mid1), (node[1], Y[1], mid2), (node[2], Y[2], mid3), (node[3], Y[3], Y[6])):
    fig.line(x, lo, x, hi, width=2)
for a, b, y in ((node[0], node[1], mid1), (node[1], node[2], mid2), (node[2], node[3], mid3)):
    fig.line(a, y, b, y, width=2)
for k, (name, ex) in enumerate(tips):
    fig.line(node[min(k, 3)], Y[k], 436, Y[k], width=2)
    fig.text(442, Y[k] + 1, name, anchor="start", weight="bold")
    fig.text(442, Y[k] + 17, ex, anchor="start")
fig.text(490, 384, "Branches without a figure: under 0.1% in all")
fig.save(__file__)
