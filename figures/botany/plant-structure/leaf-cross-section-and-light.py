"""Cross-section of a leaf drawn to scale (schematic cells) beside the computed fraction of red and
green light left at each depth, exp(-k z), for assumed mesophyll absorptions of 90% and 75%.
Used by botany/plant-structure/leaves."""
import random
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

EP, PAL, SPO = 20, 80, 120          # thickness of the layers, micrometres
S, X0, X1, Y0 = 1.3, 20, 306, 62    # px per micrometre, edges of the section, top


def y(z):
    return Y0 + S * z


BOT = 2 * EP + PAL + SPO
fig = Svg(660, 430, 13)
fig.text(163, 24, "Section of a leaf", 14, weight="bold")
fig.text(545, 24, "Light left at each depth", 14, weight="bold")
fig.line(X0, y(0) - 2, X1, y(0) - 2, OCHRE, 4)
n = 8
w = (X1 - X0) / n
for i in range(n):
    fig.rect(X0 + i * w, y(0), w, S * EP, "#f1ead9", INK, 1.2, 4)
STOMA = 5                            # epidermal cell replaced by the pore
for i in range(n):
    if i != STOMA:
        fig.rect(X0 + i * w, y(BOT - EP), w, S * EP, "#f1ead9", INK, 1.2, 4)
        fig.line(X0 + i * w, y(BOT) + 1, X0 + (i + 1) * w, y(BOT) + 1, OCHRE, 2)
sx = X0 + (STOMA + 0.5) * w
for s in (-1, 1):
    fig.rect(sx + s * 11 - 6.5, y(BOT - EP) + 4, 13, 18, "#a9c48a", INK, 1.2, 6)
pitch = 22 * S
for i in range(10):
    fig.rect(X0 + 2 + i * pitch, y(EP) + 1, 20 * S, S * PAL - 3, "#a9c48a", GREEN, 1.4, 11)
random.seed(4)
vx, vy = 88, y(EP + PAL + 52)
cells = []
for _ in range(6000):
    r = random.uniform(13, 18)
    x, yy = random.uniform(X0 + r, X1 - r), random.uniform(y(EP + PAL) + r, y(BOT - EP) - r)
    if (x - vx) ** 2 + (yy - vy) ** 2 < (r + 38) ** 2 or (x - sx) ** 2 + (yy - y(BOT - EP)) ** 2 < (r + 30) ** 2:
        continue
    if all((x - a) ** 2 + (yy - b) ** 2 > (r + c - 1) ** 2 for a, b, c in cells):
        cells.append((x, yy, r))
for x, yy, r in cells:
    fig.circle(x, yy, r, "#cfdfba", GREEN, 1.4)
fig.circle(vx, vy, 36, "#fbf8f2", INK, 1.6)
fig.text(vx, vy - 9, "xylem", color=BLUE)
fig.line(vx - 34, vy, vx + 34, vy, INK, 1, "3 3")
fig.text(vx, vy + 18, "phloem", color=RED)
fig.arrow(sx, y(BOT) + 38, sx, y(BOT - EP) - 14, BLUE)
fig.text(sx - 10, y(BOT) + 36, "CO_2 in", color=BLUE, anchor="end")
LX = 316
for z, a, b in ((0, "cuticle", ""), (EP / 2 + 5, "epidermis", ""), (EP + PAL / 2, "palisade", "mesophyll"),
                (EP + PAL + SPO / 2, "spongy", "mesophyll"), (BOT - EP / 2, "guard cells", "in epidermis")):
    fig.text(LX, y(z) + (4 if z else 0), a, anchor="start")
    if b:
        fig.text(LX, y(z) + 20, b, anchor="start")
fig.line(X0, 408, X0 + 50 * S, 408, INK, 2.5)
fig.text(X0 + 50 * S + 8, 413, "50 µm", anchor="start")
# graph
G0, G1 = 440, 640


def gx(f):
    return G0 + (G1 - G0) * f


for z in (EP, EP + PAL, BOT - EP):
    fig.line(G0, y(z), G1, y(z), "#a59c90", 1, "3 4")
fig.line(G0, y(0), G0, y(BOT), INK, 1.4)
fig.line(G0, y(BOT), G1, y(BOT), INK, 1.4)
for f in (0, 0.5, 1):
    fig.line(gx(f), y(BOT), gx(f), y(BOT) + 5)
    fig.text(gx(f) - (6 if f == 1 else 0), y(BOT) + 20, f"{100 * f:.0f}%")
fig.text((G0 + G1) / 2, y(BOT) + 40, "of the light entering the mesophyll")
for absorbed, col, dash in ((0.90, RED, None), (0.75, GREEN, "7 4")):
    k = -log(1 - absorbed) / (PAL + SPO)
    pts = [(gx(1), y(0)), (gx(1), y(EP))]
    pts += [(gx(exp(-k * z)), y(EP + z)) for z in [200 * i / 60 for i in range(61)]]
    pts.append((pts[-1][0], y(BOT)))
    fig.path(pts, col, 2.2, dash)
fig.text(453, y(EP + 34), "red", color=RED, anchor="start")
fig.arrow(480, y(EP + 34) - 4, gx(exp(-log(10) * 34 / 200)) - 4, y(EP + 34) - 4, RED, 1.2)
fig.text(580, y(EP + PAL + 28), "green", color=GREEN, anchor="start")
fig.save(__file__)
