"""Stages of vesicle transport (a) and the bending energy each patch of coat must supply (b).

Panel b plots 100 nm^2 * 2 kappa / R^2 with kappa = 20 k_B T, for a sphere made from a flat membrane.
Used by content/cell-biology/trafficking-and-cytoskeleton/vesicle-transport.md
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

f = Svg(660, 520, 13)
f.text(16, 22, "a  One round of transport", 14, anchor="start", weight="bold")
f.line(20, 70, 20, 190, OCHRE, 5)
f.line(640, 70, 640, 190, BLUE, 5)
f.text(16, 52, "donor", color=OCHRE, anchor="start")
f.text(644, 52, "target", color=BLUE, anchor="end")
Y = 130


def ves(x, coat=False):
    f.circle(x, Y, 22, stroke=OCHRE, width=3)
    for dx, dy in ((-7, -5), (6, -7), (0, 7)):
        f.circle(x + dx, Y + dy, 3, fill=INK, width=0.5)
    if coat:
        for k in range(12):
            a = 2 * pi * k / 12
            f.rect(x + 29 * cos(a) - 3.5, Y + 29 * sin(a) - 3.5, 7, 7, fill=GREEN, stroke="none")


ves(72, True)
ves(210)
ves(350)
ves(560)
f.arrow(112, Y, 178, Y)
f.arrow(242, Y, 318, Y)
f.arrow(382, Y, 524, Y)
f.circle(350, Y - 27, 5, fill=RED, stroke=RED)
f.text(350, Y - 38, "Rab-GTP", color=RED)
f.path([(583, Y - 4), (597, Y - 10), (611, Y - 1), (637, Y - 7)], RED, 2.4)
f.path([(583, Y + 6), (597, Y + 1), (611, Y + 9), (637, Y + 2)], BLUE, 2.4)
f.text(605, Y - 22, "SNAREs", color=RED)
for x, a, b in ((72, "1  budding", "coat (squares)"), (210, "2  uncoating", "GTP hydrolysed"),
                (350, "3  addressing", "Rab finds a tether"), (560, "4  docking, fusion", "SNAREs zip up")):
    f.text(x, 186, a, weight="bold")
    f.text(x, 204, b)
f.text(16, 246, "b  Bending energy per 100 nm^2 of coat, in units of k_BT", 14, anchor="start", weight="bold")
X = lambda r: 80 + (r - 20) * 5.6
G = lambda e: 470 - e * 19.5
f.line(80, 262, 80, 470)
f.line(80, 470, 530, 470)
for r in range(20, 101, 20):
    f.line(X(r), 470, X(r), 475)
    f.text(X(r), 490, str(r))
for e in range(0, 11, 2):
    f.line(75, G(e), 80, G(e))
    f.text(70, G(e) + 5, str(e), anchor="end")
f.text(305, 511, "vesicle radius R / nm")
E = lambda r: 100 * 2 * 20 / r**2
f.path([(X(20 + 80 * i / 80), G(E(20 + 80 * i / 80))) for i in range(81)], BLUE, 2.4)
for r in (25, 40, 80):
    f.circle(X(r), G(E(r)), 4.5, fill=RED, stroke=RED)
    f.text(X(r) + 10, G(E(r)) - 8, f"R = {r} nm: {E(r):.1f}", anchor="start")
f.text(400, 300, "total for the sphere: 8πκ ≈ 500 k_BT,", anchor="middle")
f.text(400, 319, "whatever its radius", anchor="middle")
f.save(__file__)
