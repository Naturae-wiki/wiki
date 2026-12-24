"""Stages of an animal mitosis with two chromosomes, and the distances during anaphase.

Top: prophase, prometaphase, metaphase, anaphase, telophase with cytokinesis (schematic).
Bottom: spindle length P(t) = 12 + 1.0 t, kinetochore-to-pole distance D(t) = 6 - 1.2 t until
t = 4 min, then constant, and separation of the sisters S = P - 2 D (micrometres, minutes).
Used by content/cell-biology/cell-division/mitosis.md
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

f = Svg(660, 500, font=13)
GREY = "#a39a8c"


def oval(x, y, a, b, color, width=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    f.raw(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


def chromatid(x, y, col, h=9, bend=0):
    """One chromatid: arms trail by `bend` pixels behind the centromere; blue ones carry a white bar."""
    f.path([(x + bend, y - h), (x, y), (x + bend, y + h)], col, 5)
    f.circle(x, y, 2, fill=PAPERW, stroke="none")


PAPERW = "#ffffff"
Y = 100
X = [66, 198, 330, 462, 594]
for x, s in zip(X, ["Prophase", "Prometaphase", "Metaphase", "Anaphase", "Telophase"]):
    f.text(x, 22, s, weight="bold")

pole = lambda x, y: f.circle(x, y, 4, fill=GREEN, stroke=GREEN)
# prophase
oval(X[0], Y, 58, 58, INK)
oval(X[0], Y, 34, 34, INK, 1.4)
pole(X[0] - 24, Y - 40); pole(X[0] + 24, Y - 40)
for dx, dy, c, h in ((-12, 0, RED, 14), (13, 4, BLUE, 9)):
    chromatid(X[0] + dx - 3, Y + dy, c, h); chromatid(X[0] + dx + 3, Y + dy, c, h)
# prometaphase
oval(X[1], Y, 58, 58, INK)
oval(X[1], Y, 36, 36, INK, 1.2, "4 9")
pole(X[1] - 44, Y); pole(X[1] + 44, Y)
f.line(X[1] - 40, Y, X[1] - 11, Y - 16, GREEN, 1.3); f.line(X[1] + 40, Y, X[1] - 1, Y - 16, GREEN, 1.3)
f.line(X[1] - 40, Y, X[1] + 9, Y + 20, GREEN, 1.3)
f.line(X[1] + 40, Y, X[1] + 20, Y - 4, GREEN, 1.3, "3 3")
chromatid(X[1] - 9, Y - 16, RED, 14); chromatid(X[1] - 3, Y - 16, RED, 14)
chromatid(X[1] + 11, Y + 20, BLUE); chromatid(X[1] + 17, Y + 20, BLUE)
# metaphase
oval(X[2], Y, 58, 58, INK)
f.line(X[2], Y - 46, X[2], Y + 46, GREY, 1.2, "3 4")
for s in (-1, 1):
    pole(X[2] + s * 46, Y)
    for dy in (-18, 18):
        f.line(X[2] + s * 42, Y, X[2] + s * 5, Y + dy, GREEN, 1.3)
    f.line(X[2] + s * 42, Y, X[2] - s * 14, Y, GREEN, 1.3)
    chromatid(X[2] + s * 3, Y - 18, RED, 14); chromatid(X[2] + s * 3, Y + 18, BLUE)
# anaphase
oval(X[3], Y, 62, 54, INK)
f.line(X[3] - 50, Y, X[3] + 14, Y - 2, GREEN, 1.3); f.line(X[3] + 50, Y, X[3] - 14, Y + 2, GREEN, 1.3)
for s in (-1, 1):
    pole(X[3] + s * 52, Y)
    for dy in (-17, 17):
        f.line(X[3] + s * 50, Y, X[3] + s * 28, Y + dy, GREEN, 1.3)
    chromatid(X[3] + s * 27, Y - 17, RED, 12, -s * 9); chromatid(X[3] + s * 27, Y + 17, BLUE, 8, -s * 7)
# telophase: outline with a furrow
o = [(X[4] + 62 * cos(t), Y + 50 * sin(t) * (1 - 0.72 * 2.718 ** (-(cos(t) / 0.28) ** 2))) for t in [2 * pi * i / 48 for i in range(48)]]
f.path(o, INK, 1.6, close=True)
for s in (-1, 1):
    oval(X[4] + s * 36, Y, 17, 25, INK, 1.3)
    f.path([(X[4] + s * 36, Y - 17), (X[4] + s * 39, Y - 9), (X[4] + s * 35, Y - 2)], RED, 3.5)
    f.path([(X[4] + s * 36, Y + 6), (X[4] + s * 33, Y + 12), (X[4] + s * 37, Y + 17)], BLUE, 3.5)
    f.circle(X[4], Y + s * 14.5, 3.2, fill=OCHRE, stroke=OCHRE)
for x, a, b in zip(X, ["DNA condenses,", "envelope breaks,", "all attached to both", "sisters part and", "two nuclei form,"],
                   ["poles move apart", "kinetochores attach", "poles, held at the plate", "go to opposite poles", "ring closes the cell"]):
    f.text(x, 178, a); f.text(x, 195, b)
f.line(20, 212, 640, 212, "#c9c1b4", 1)

# graph
f.text(20, 236, "Distances in anaphase (model cell of the example)", anchor="start", weight="bold")
x0, y0, W, H = 70, 455, 370, 190
gx = lambda t: x0 + W * t / 6
gy = lambda v: y0 - H * v / 20
f.line(x0, y0, x0 + W, y0); f.line(x0, y0, x0, y0 - H)
for t in range(7):
    f.line(gx(t), y0, gx(t), y0 + 5); f.text(gx(t), y0 + 20, str(t))
for v in (0, 5, 10, 15, 20):
    f.line(x0 - 5, gy(v), x0, gy(v)); f.text(x0 - 9, gy(v) + 4, str(v), anchor="end")
f.text(x0 + W / 2, 494, "minutes after the sisters separate")
f.raw(f'<text x="24" y="{y0 - H / 2}" font-size="13" fill="{INK}" text-anchor="middle" transform="rotate(-90 24 {y0 - H / 2:.0f})">distance (µm)</text>')
P = lambda t: 12 + 1.0 * t
D = lambda t: 6 - 1.2 * min(t, 4)
S = lambda t: P(t) - 2 * D(t)
f.line(gx(4), y0, gx(4), y0 - H, GREY, 1.2, "3 4")
for fn, c, d in ((P, INK, None), (S, RED, "8 4"), (D, GREEN, "2 4")):
    f.path([(gx(t), gy(fn(t))) for t in (0, 4, 6)], c, 2.4, d)
f.text(452, gy(P(6)) + 0, "pole to pole", anchor="start")
f.text(452, gy(S(6)) + 6, "sister to sister", anchor="start", color=RED)
f.text(452, gy(D(6)) + 5, "kinetochore to pole", anchor="start", color=GREEN)
f.text(452, 340, "before 4 min: anaphase A and B", anchor="start")
f.text(452, 360, "after 4 min: anaphase B alone", anchor="start")
print([(t, P(t), D(t), S(t)) for t in (0, 2, 4, 6)])
f.save(__file__)
