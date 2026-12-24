"""Left: mean activity coefficient of NaCl in water at 25 °C against molality (values evaluated from measurements by
Partanen and Partanen 2020, CC BY; below 0.2 mol/kg their fitted equation). Right: activity coefficients of single
ions of charge 1, 2 and 3 against ionic strength from the Davies equation.

Used by content/physical-chemistry/electrochemistry/activity-and-ionic-strength.md
"""
import sys
from math import exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

DATA = [(0.3, .710), (0.4, .695), (0.5, .684), (0.6, .676), (0.7, .671), (0.8, .667), (0.9, .664), (1, .662), (1.2, .661),
        (1.4, .663), (1.6, .666), (1.8, .671), (2, .677), (2.5, .696), (3, .721), (3.5, .752), (4, .788), (4.5, .829),
        (5, .877), (5.5, .930), (6, .991)]
fit = [(m, exp(-1.1744 * sqrt(m) / (1 + 1.4 * sqrt(m)) + 0.0716 * m)) for m in (0.2 * (n / 30) ** 2 for n in range(31))]

fig = Svg(660, 340)
Y, H = 280, 225


def axes(x, w, title, xt, xs, xmax):
    fig.text(x + w / 2, 22, title, 15, weight="bold")
    fig.line(x, Y, x + w + 6, Y)
    fig.line(x, Y, x, Y - H - 8)
    for v in (0, 0.2, 0.4, 0.6, 0.8, 1):
        fig.line(x - 5, Y - H * v, x, Y - H * v)
        fig.text(x - 8, Y - H * v + 5, f"{v:g}", 13, anchor="end")
    for v in xs:
        fig.line(x + w * v / xmax, Y, x + w * v / xmax, Y + 5)
        fig.text(x + w * v / xmax, Y + 20, f"{v:g}", 13)
    fig.text(x + w / 2, Y + 43, xt, 13)
    fig.line(x, Y - H, x + w, Y - H, "#9b9488", 1.2, "3 4")
    return lambda a, b: (x + w * a / xmax, Y - H * b)


p = axes(62, 240, "Sodium chloride, measured", "molality / (mol/kg)", range(7), 6)
fig.path([p(*q) for q in fit + DATA], BLUE, 2.6)
fig.circle(*p(1.2, 0.661), 4, fill=BLUE, stroke=BLUE)
fig.text(*p(1.35, 0.55), "minimum, 0.661", 13, BLUE, "start")
fig.text(*p(3, 1.03), "ideal solution", 13)
fig.raw(f'<text transform="translate(20 168) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
        'activity coefficient</text>')
p = axes(398, 215, "Effect of the ionic charge", "ionic strength / (mol/L)", (0, 0.02, 0.04, 0.06, 0.08, 0.1), 0.1)
for z, col, dash in ((1, BLUE, None), (2, RED, "9 4"), (3, OCHRE, "2 4")):
    pts = []
    for n in range(41):
        i = 0.1 * (n / 40) ** 2
        pts.append((i, 10 ** (-0.51 * z * z * (sqrt(i) / (1 + sqrt(i)) - 0.3 * i))))
    fig.path([p(*q) for q in pts], col, 2.6, dash)
    fig.text(*p(0.066, {1: 0.85, 2: 0.46, 3: 0.18}[z]), f"charge ±{z}", 14, col, "start")
fig.save(__file__)
