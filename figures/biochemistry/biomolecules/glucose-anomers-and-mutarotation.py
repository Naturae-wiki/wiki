"""Alpha and beta D-glucopyranose in equilibrium through the open chain (Fischer projection), and the computed
specific rotation of a solution that starts from either pure anomer, against (k_f + k_r) t.

Used by content/biochemistry/biomolecules/monosaccharides.md
"""
import sys
from math import cos, exp, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import BLUE, INK, RED, Svg

fig = Svg(660, 470)
V = [(cos(radians(a)), sin(radians(a))) for a in (90, 30, -30, -90, -150, 150)]  # O, C1 ... C5
R = 1.9
ATOMS = [("O", *V[0])] + [("", *v) for v in V[1:]] + [
    ("OH", V[1][0] * R, V[1][1] * R), ("OH", V[2][0] * R, V[2][1] * R), ("OH", 0, -R),
    ("<HO", V[4][0] * R, V[4][1] * R), ("", V[5][0] * R, V[5][1] * R), ("<HO", V[5][0] * R - 0.87, V[5][1] * R - 0.45)]


def bonds(anomer):
    """Numbering clockwise, seen from above: CH2OH up; OH up at C3, down at C2 and C4."""
    return [(k, (k + 1) % 6, 1) for k in range(6)] + [
        (1, 6, anomer), (2, 7, "hash"), (3, 8, "wedge"), (4, 9, "hash"), (5, 10, "wedge"), (10, 11, 1)]


for x, kind, name, c in ((118, "hash", "α-D-glucopyranose", BLUE), (545, "wedge", "β-D-glucopyranose", RED)):
    p = fig.molecule(ATOMS, bonds(kind), x, 100, 34, colors={6: c})
    fig.text(p[1][0] - 11, p[1][1] + 9, "1", 13, c, weight="bold")
    fig.text(x, 205, name, 14, c, weight="bold")

X = 330
rows = [58, 88, 118, 148]
fig.line(X, 38, X, 166)
fig.text(X - 5, 34, "CHO", 14, anchor="start")
for k, (y, right) in enumerate(zip(rows, (True, False, True, True))):
    fig.line(X - 20, y, X + 20, y)
    fig.text(X + 24, y + 5, "OH" if right else "H", 14, anchor="start")
    fig.text(X - 24, y + 5, "H" if right else "HO", 14, anchor="end")
fig.text(X - 5, 180, "CH_2OH", 14, anchor="start")
fig.text(X, 205, "open chain (traces)", 14, weight="bold")
fig.equilibrium(222, 118, 268)
fig.equilibrium(392, 118, 438)

A, B, EQ = 112.2, 18.7, 52.7
x0, x1, y0, y1 = 80, 500, 425, 235


def px(t):
    return x0 + (x1 - x0) * t / 5


def py(a):
    return y0 - (y0 - y1) * a / 120


fig.line(x0, y0, x1, y0)
fig.line(x0, y0, x0, y1)
for a in (0, 40, 80, 120):
    fig.line(x0 - 5, py(a), x0, py(a))
    fig.text(x0 - 9, py(a) + 5, str(a), 13, anchor="end")
for t in range(6):
    fig.line(px(t), y0, px(t), y0 + 5)
    fig.text(px(t), y0 + 20, str(t), 13)
fig.text((x0 + x1) / 2, 462, "(k_f + k_r) t", 14)
fig.raw(f'<text transform="translate(24,330) rotate(-90)" font-size="13" fill="{INK}" text-anchor="middle">specific rotation (°)</text>')
for a, c, d in ((A, BLUE, None), (B, RED, "7 4")):
    fig.path([(px(5 * k / 60), py(EQ + (a - EQ) * exp(-5 * k / 60))) for k in range(61)], c, 2.2, d)
fig.line(px(0), py(EQ), px(5), py(EQ), INK, 1, "2 4")
fig.text(px(0.75), py(92), "from pure α (+112.2)", 13, BLUE, "start")
fig.text(px(0.75), py(20), "from pure β (+18.7)", 13, RED, "start")
fig.text(px(5) + 8, py(EQ) + 5, "+52.7: 36% α, 64% β", 13, anchor="start")
fig.save(__file__)
