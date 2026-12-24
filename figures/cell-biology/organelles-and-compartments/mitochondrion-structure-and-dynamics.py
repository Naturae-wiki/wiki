"""Mitochondrion: compartments in section, and the cycle of fusion, fission and mitophagy.

Used by content/cell-biology/organelles-and-compartments/mitochondria.md.
The inner membrane is one continuous computed outline: an ellipse with folds (cristae) let in.
"""
import sys
from math import cos, pi, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 500, font=14)
CX, CY = 215, 128


def ellipse(cx, cy, a, b, n=48):
    return [(cx + a * cos(2 * pi * i / n), cy + b * sin(2 * pi * i / n)) for i in range(n)]


def side(sign, folds, a=172, b=74, w=8):
    """Half of the inner membrane, left to right; folds: (x offset, y offset of the tip)."""
    y = lambda x: CY + sign * b * sqrt(max(0, 1 - (x / a) ** 2))
    pts, x = [], -a
    for f, tip in folds:
        while x < f - 6:
            pts.append((CX + x, y(x)))
            x += 9
        ty = CY + tip
        neck = [(CX + f - 3, y(f)), (CX + f - 3, y(f) - sign * 9), (CX + f - w, y(f) - sign * 16)]
        pts += neck
        pts += [(CX + f - w * cos(t), ty - sign * w * sin(t)) for t in (0, pi / 4, pi / 2, 3 * pi / 4, pi)]
        pts += [(2 * (CX + f) - px, py) for px, py in neck[::-1]]
        x = f + 9
    while x < a:
        pts.append((CX + x, y(x)))
        x += 9
    return pts + [(CX + a, CY)]


fig.text(20, 24, "a  Compartments (section)", 15, anchor="start", weight="bold")
fig.path(ellipse(CX, CY, 188, 88), INK, 2.4, fill="#efe6d2", close=True)
top = side(-1, [(-120, 18), (-60, 36), (0, 10), (60, 36), (120, 18)])
bottom = side(1, [(-90, -20), (-30, -34), (30, -34), (90, -20)])
fig.path(top + bottom[::-1], RED, 2.2, fill="#dbe6ee", close=True)
# mtDNA rings and ribosomes in the matrix
fig.circle(CX - 146, CY + 2, 8, stroke=GREEN, width=2)
fig.circle(CX + 30, CY - 57, 7, stroke=GREEN, width=2)
for dx, dy in ((-90, -42), (-75, -10), (-45, 8), (-60, 57), (45, 18), (75, -12), (92, -42), (118, 38), (148, -10)):
    fig.circle(CX + dx, CY + dy, 2.4, fill=INK, stroke="none")

labels = [(48, "outer membrane (porins)", CX + 142, CY - 57.7), (78, "intermembrane space", CX + 163, CY - 34),
          (108, "inner membrane", CX + 167, CY - 18), (138, "matrix", CX + 156, CY + 18),
          (168, "ribosome", CX + 122, CY + 38), (198, "crista (fold)", CX + 98, CY + 46)]
for y, s, x, yy in labels:
    fig.line(x, yy, 436, y - 5, INK, 1)
    fig.text(442, y, s, 14, anchor="start")
fig.line(CX - 145, CY + 10, 52, 232, GREEN, 1)
fig.text(20, 246, "mitochondrial DNA", 14, GREEN, "start")

fig.line(20, 262, 640, 262, "#b9ae9c", 1)
fig.text(20, 288, "b  Fusion, fission and removal", 15, anchor="start", weight="bold")


def small(cx, cy, a, b, damaged=False):
    fig.path(ellipse(cx, cy, a, b, 28), INK, 2, "5 4" if damaged else None,
             "#e6cfc4" if damaged else "#dbe6ee", True)
    n = int(a // 11)
    for k in range(-n + 1, n):
        h = b * sqrt(1 - (k * 11 / a) ** 2)
        s = 1 if k % 2 else -1
        fig.line(cx + k * 11, cy + s * (h - 2), cx + k * 11, cy - s * h * 0.25, RED, 1.8)


small(110, 372, 80, 24)
small(348, 332, 38, 20)
small(348, 414, 38, 20, True)
fig.arrow(298, 326, 186, 350, BLUE)
fig.arrow(196, 364, 300, 341, OCHRE)
fig.arrow(194, 384, 296, 408, OCHRE)
fig.text(232, 320, "fusion", 14, BLUE, weight="bold")
fig.text(240, 424, "fission", 14, OCHRE, weight="bold")
fig.text(110, 424, "mixed contents", 13)
fig.text(348, 304, "healthy: high Δψ", 13)
fig.text(348, 454, "damaged: low Δψ", 13)
fig.arrow(394, 414, 474, 414, RED)
fig.text(434, 402, "mitophagy", 14, RED, weight="bold")
fig.path(ellipse(536, 414, 56, 34, 28), INK, 2, fill="#efe6d2", close=True)
fig.path(ellipse(536, 414, 49, 28, 28), INK, 1.4, close=True)
small(536, 414, 34, 17, True)
fig.text(536, 466, "autophagosome,", 13)
fig.text(536, 483, "then lysosome", 13)
fig.text(442, 316, "fusion: Mfn1, Mfn2, Opa1", 13, BLUE, "start")
fig.text(442, 336, "fission: Drp1", 13, OCHRE, "start")
fig.text(442, 356, "tagging: PINK1, Parkin", 13, RED, "start")
fig.save(__file__)
