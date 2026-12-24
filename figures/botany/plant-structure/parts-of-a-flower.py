"""Schematic longitudinal section of a flower with a superior ovary, its four whorls labelled, and
three positions of the ovary. Used by botany/plant-structure/flowers."""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 400, font=14)


def petal(x0, y0, angle, length, width, color, fill, n=16):
    """Lens-shaped organ growing from (x0, y0) at an angle from the vertical (radians)."""
    ux, uy, pts = sin(angle), -cos(angle), []
    for side in (1, -1):
        for i in range(n + 1):
            t = i / n if side == 1 else 1 - i / n
            w = side * width * sin(pi * t ** 1.4)
            pts.append((x0 + length * t * ux - w * uy, y0 + length * t * uy + w * ux))
    fig.path(pts, color, 1.7, fill=fill, close=True)


X, Y = 210, 290
for s in (-1, 1):
    petal(X + s * 24, Y + 2, s * 1.35, 92, 9, GREEN, "#dfe9d3")
    petal(X + s * 22, Y - 4, s * 0.92, 168, 21, RED, "#f1dcd6")
fig.path([(X - 7, 372), (X - 7, Y + 26), (X - 28, Y + 4), (X - 20, Y - 6), (X + 20, Y - 6), (X + 28, Y + 4),
          (X + 7, Y + 26), (X + 7, 372)], INK, 1.7, fill="#e8e4d8", close=True)
for s in (-1, 1):
    fig.line(X + s * 19, Y - 7, X + s * 50, Y - 118, OCHRE, 2.4)
    fig.raw(f'<ellipse cx="{X + s * 52}" cy="{Y - 130}" rx="9" ry="17" fill="#f5e6cc" stroke="{OCHRE}" stroke-width="1.8"/>')
ov = [(X + 17 * sin(2 * pi * i / 40), Y - 34 - 28 * cos(2 * pi * i / 40)) for i in range(40)]
fig.rect(X - 4, Y - 150, 8, 92, "#d9e5ee", BLUE, 1.7)
fig.path(ov, BLUE, 1.8, fill="#d9e5ee", close=True)
fig.raw(f'<ellipse cx="{X}" cy="{Y - 154}" rx="14" ry="7" fill="#d9e5ee" stroke="{BLUE}" stroke-width="1.8"/>')
for dy in (-46, -26):
    fig.circle(X, Y + dy, 6, "#fbf8f2", BLUE)


def label(x, y, s, tx, ty, color, anchor):
    fig.line(x + (4 if anchor == "start" else -4) * -1, y - 5, tx, ty, "#8a8378", 1)
    fig.text(x, y, s, 14, color, anchor)


fig.text(X, 24, "Parts of a flower", 15, weight="bold")
label(290, 76, "stigma", X + 14, Y - 154, BLUE, "start")
label(140, 90, "anther", X - 58, Y - 143, OCHRE, "end")
label(112, 130, "filament", X - 40, Y - 82, OCHRE, "end")
label(62, 160, "petal", X - 116, Y - 82, RED, "end")
label(78, 332, "sepal", X - 72, Y - 6, GREEN, "end")
label(302, 114, "style", X + 5, Y - 140, BLUE, "start")
label(356, 262, "ovary", X + 16, Y - 30, BLUE, "start")
label(356, 290, "ovules", X + 7, Y - 24, BLUE, "start")
label(300, 330, "receptacle", X + 18, Y + 14, INK, "start")
label(270, 366, "pedicel", X + 8, Y + 62, INK, "start")

fig.line(440, 20, 440, 385, "#c9c2b4", 1)
fig.text(550, 24, "Position of the ovary", 15, weight="bold")
XC = 545
for name, yc, kind in (("superior", 72, 0), ("half-enclosed by a cup", 190, 1), ("inferior", 320, 2)):
    if kind == 0:
        fig.path([(XC - 16, yc + 20), (XC + 16, yc + 20), (XC + 4, yc + 34), (XC - 4, yc + 34)], INK, 1.5, fill="#e8e4d8", close=True)
        y1, xe = yc + 20, 14
    elif kind == 1:
        cup = [(XC + 27 * cos(pi * i / 20), yc - 4 + 32 * sin(pi * i / 20)) for i in range(21)]
        fig.path(cup, INK, 4)
        y1, xe = yc - 4, 27
    else:
        cup = [(XC + 20 * cos(2 * pi * i / 30), yc + 4 + 27 * sin(2 * pi * i / 30)) for i in range(30)]
        fig.path(cup, INK, 1.5, fill="#e8e4d8", close=True)
        y1, xe = yc - 18, 10
    for s in (-1, 1):
        fig.line(XC + s * xe, y1, XC + s * (xe + 42), y1 - 26, RED, 3)
        fig.line(XC + s * xe, y1, XC + s * (xe + 12), y1 - 38, OCHRE, 2)
    fig.raw(f'<ellipse cx="{XC}" cy="{yc + 4}" rx="12" ry="16" fill="#d9e5ee" stroke="{BLUE}" stroke-width="1.8"/>')
    fig.line(XC, yc - 12, XC, yc - 38, BLUE, 3)
    fig.line(XC, yc + 33, XC, yc + 46, INK, 3)
    fig.text(XC, yc + 63, name, 14)
fig.save(__file__)
