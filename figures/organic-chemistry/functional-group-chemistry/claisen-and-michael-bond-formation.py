"""Claisen condensation of ethyl ethanoate (three stages) and Michael addition of a stabilised enolate to but-3-en-2-one.
Used by organic-chemistry/functional-group-chemistry/claisen-condensation-and-michael-addition."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

fig = Svg(660, 420)
S = 36


def dots(x, y):
    for s in (-3.2, 3.2):
        fig.circle(x + s, y, 1.7, BLUE, BLUE, 0.5)


y = 100
fig.text(14, 24, "Claisen: the tetrahedral intermediate expels ethoxide", 14, anchor="start", weight="bold")
t = fig.molecule([("", 0, 0), ("O^−", 0, 1.1), ("<H_3C", -1, 0), ("OEt", 0, -1.1), ("", 0.95, -0.4), ("", 1.8, 0.1),
                  ("O", 1.8, 1.1), ("OEt", 2.65, -0.4)],
                 [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (4, 5, 1), (5, 6, 2), (5, 7, 1)], 100, y, scale=S)
dots(t[1][0], t[1][1] - 13)
fig.curved(t[1][0] - 7, t[1][1] - 16, t[1][0] - 38, t[1][1] + 6, t[0][0] - 5, (t[0][1] + t[1][1]) / 2)
my = (t[0][1] + t[3][1]) / 2
fig.curved(t[0][0] - 4, my, t[0][0] - 34, my + 8, t[3][0] - 10, t[3][1] - 2)
fig.equilibrium(192, y, 240)
fig.text(216, y - 14, "− EtO^−", 13)
K = [("<H_3C", 0, 0), ("", 0.87, 0.5), ("O", 0.87, 1.5), ("", 1.74, 0), ("", 2.61, 0.5), ("O", 2.61, 1.5), ("OEt", 3.48, 0)]
KB = [(0, 1, 1), (1, 2, 2), (1, 3, 1), (3, 4, 1), (4, 5, 2), (4, 6, 1)]
fig.molecule(K, KB, 325, y, scale=S)
fig.arrow(420, y, 482, y)
fig.text(451, y - 12, "+ EtO^−", 13)
fig.text(451, y + 20, "− EtOH", 13)
k = fig.molecule(K, KB, 570, y, scale=S)
fig.text(k[3][0], k[3][1] + 20, "−", 18, RED, weight="bold")
dots(k[3][0], k[3][1] + 7)
fig.text(325, y + 62, "β-keto ester", 13)
fig.text(570, y + 62, "its enolate: the driving force", 13)
fig.line(14, 190, 646, 190, "#d0c7ba", 1)
y = 290
fig.text(14, 214, "Michael: the enolate attacks the β carbon of an enone", 14, anchor="start", weight="bold")
d = fig.molecule([("CH", 0, 0), ("<EtO_2C", -0.4, 0.9), ("<EtO_2C", -0.4, -0.9)], [(0, 1, 1), (0, 2, 1)], 70, y, scale=S)
fig.text(d[0][0] + 22, d[0][1] - 5, "−", 16, RED, weight="bold")
dots(d[0][0] + 1, d[0][1] - 14)
e = fig.molecule([("<H_2C", 0, 0), ("", 0.95, 0.5), ("", 1.82, 0), ("O", 1.82, -1), ("CH_3", 2.69, 0.5)],
                 [(0, 1, 2), (1, 2, 1), (2, 3, 2), (2, 4, 1)], 225, y + 10, scale=S)
fig.text(e[0][0] - 4, e[0][1] + 24, "β", 14, BLUE)
fig.text(e[1][0], e[1][1] - 10, "α", 14, BLUE)
fig.curved(d[0][0] + 8, d[0][1] - 20, d[0][0] + 45, y - 52, e[0][0] - 8, e[0][1] - 11)
ax, ay = (e[0][0] + e[1][0]) / 2, (e[0][1] + e[1][1]) / 2
bx, by = (e[1][0] + e[2][0]) / 2, (e[1][1] + e[2][1]) / 2
fig.curved(ax + 4, ay + 5, ax + 16, ay + 26, bx - 4, by + 5)
cy = (e[2][1] + e[3][1]) / 2
fig.curved(e[2][0] + 6, cy, e[2][0] + 32, cy + 4, e[3][0] + 10, e[3][1] + 1)
fig.arrow(306, y, 372, y)
fig.text(339, y - 12, "then + H^+", 13)
fig.molecule([("", 0, 0), ("<EtO_2C", -0.4, 0.9), ("<EtO_2C", -0.4, -0.9), ("", 0.95, 0.4), ("", 1.8, -0.1), ("", 2.65, 0.4),
              ("O", 2.65, 1.4), ("CH_3", 3.5, -0.1)],
             [(0, 1, 1), (0, 2, 1), (0, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 2), (5, 7, 1)], 520, y, scale=S)
fig.text(520, y + 66, "1,5-dicarbonyl pattern", 13)
fig.text(330, 404, "Et is the ethyl group. Red arrows show electron pairs.", 13, italic=True)
fig.save(__file__)
