"""Cross-section of a motile axoneme (9 + 2), drawn to scale, and how sliding of two doublets becomes a bend.

Doublets 66 nm apart on a ring of radius 66 / (2 sin 20 deg) = 96 nm; the two bent doublets have equal lengths.
Used by content/cell-biology/trafficking-and-cytoskeleton/cilia-and-flagella.md
"""
import sys
from math import cos, pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

f = Svg(660, 420, 14)
S = 1.32                                   # px per nm
CX, CY, R = 165, 205, 66 / (2 * sin(pi / 9)) * S
r = 12.5 * S


def P(ang, rad):                           # ang clockwise from the top, degrees
    a = ang * pi / 180
    return CX + rad * sin(a), CY - rad * cos(a)


f.text(CX, 24, "Cross-section, seen from the base", weight="bold")
f.circle(CX, CY, 118 * S, stroke=OCHRE, width=2)
f.circle(CX, CY, 34, width=1.2)
for dx in (-16.5, 16.5):
    f.circle(CX + dx, CY, r - 1, fill="#e9dfcc")
for k in range(9):
    a = 40 * k
    f.line(*P(a + 5, R - r), *P(a + 5, 35), color=INK, width=1.4)            # radial spoke
    f.line(*P(a + 13, R - 6), *P(a + 27, R - 6), INK, 1.2, "2 3")            # nexin link
    f.line(*P(a + 11, R - 13), *P(a + 20, R - 16), RED, 3)                   # inner arm
    if k != 4:                                                               # outer arm absent between 5 and 6
        f.line(*P(a + 11, R + 10), *P(a + 21, R + 11), RED, 3)
    bx, by = P(a - 7, R + 2)
    f.circle(bx, by, r, fill="#ffffff")
    ax, ay = P(a + 5, R - 1)
    f.circle(ax, ay, r, fill="#b9cddb", stroke=BLUE)
    f.text(ax, ay + 5, "A", 13)
    f.text(bx + (bx - ax) * 0.12, by + 5 + (by - ay) * 0.12, "B", 13)
f.text(CX, 388, "red: dynein arms; dotted: elastic links", 13)
f.text(CX, 407, "lines: radial spokes; outer ring: membrane", 13)

# right: straight, slid, bent
Y0, LEN, G, W = 330, 170, 26, 10


def bar(pts, color, fill):
    f.path(pts, color, W + 2)
    f.path(pts, fill, W - 1)


f.text(490, 24, "From sliding to bending", weight="bold")
for x, shift in ((350, 0), (440, 38)):
    bar([(x, Y0), (x, Y0 - LEN)], BLUE, "#b9cddb")
    bar([(x + G, Y0 - shift), (x + G, Y0 - LEN - shift)], INK, "#ffffff")
    for i in range(4):
        y = Y0 - 25 - 38 * i
        f.line(x + 6, y, x + G - 7, y - (6 if shift else 0), RED, 3)
f.arrow(440 + G + 18, 235, 440 + G + 18, 185, RED)
RC = LEN / 0.8                             # neutral radius: 0.8 rad for the outer bar
x0 = 545
C = x0 + RC
for off, col, fill in ((0, BLUE, "#b9cddb"), (G, INK, "#ffffff")):
    q = RC - off
    n = 14
    bar([(C - q * cos(LEN / q * i / n), Y0 - q * sin(LEN / q * i / n)) for i in range(n + 1)], col, fill)
for i in range(4):
    t = (25 + 38 * i) / RC
    f.line(C - (RC - 6) * cos(t), Y0 - (RC - 6) * sin(t), C - (RC - G + 7) * cos(t + .03), Y0 - (RC - G + 7) * sin(t + .03), RED, 3)
for x in (350, 545):
    f.rect(x - 12, Y0 + 2, G + 24, 9, fill=INK)
for x, a, b in ((363, "at rest", ""), (453, "no links:", "slide apart"), (560, "held at base:", "bend")):
    f.text(x, 366, a, 13)
    f.text(x, 383, b, 13)
f.text(490, 407, "dyneins push the white doublet to the tip", 13)
f.save(__file__)
