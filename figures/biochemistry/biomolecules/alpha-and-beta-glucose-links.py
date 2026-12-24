"""Maltose (alpha-1,4) and cellobiose (beta-1,4) as wedge drawings, and schematic shapes of the chains they repeat:
amylose helix, branched glycogen or amylopectin, parallel cellulose chains with hydrogen bonds between them.

Used by content/biochemistry/biomolecules/polysaccharides.md
"""
import sys
from math import cos, pi, radians, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import BLUE, GREEN, INK, PAPER, RED, Svg

fig = Svg(660, 420)
ANG = (90, 30, -30, -90, -150, 150)  # O, C1 ... C5


def v(k, r=1, dx=0):
    return (r * cos(radians(ANG[k])) + dx, r * sin(radians(ANG[k])))


D = 3.464
ATOMS = [("O" if k == 0 else "", *v(k)) for k in range(6)] + [("O" if k == 0 else "", *v(k, 1, D)) for k in range(6)]
ATOMS += [("OH", *v(2, 1.9)), ("OH", *v(3, 1.9)), ("<HO", *v(4, 1.9)), ("", *v(5, 1.9)), ("<HO", -2.5, 0.5),  # 12-16
          ("O", D / 2, 0),  # 17, the link
          ("OH", *v(1, 1.9, D)), ("OH", *v(2, 1.9, D)), ("OH", *v(3, 1.9, D)), ("", *v(5, 1.9, D)), ("OH", 1.5, 1.9)]
for cx, kind, c, name in ((165, "hash", BLUE, "maltose: α-1,4 link"), (497, "wedge", RED, "cellobiose: β-1,4 link")):
    b = [(k, (k + 1) % 6, 1) for k in range(6)] + [(6 + k, 6 + (k + 1) % 6, 1) for k in range(6)]
    b += [(2, 12, "hash"), (3, 13, "wedge"), (4, 14, "hash"), (5, 15, "wedge"), (15, 16, 1), (1, 17, kind),
          (10, 17, "hash"), (7, 18, "wedge"), (8, 19, "hash"), (9, 20, "wedge"), (11, 21, "wedge"), (21, 22, 1)]
    p = fig.molecule(ATOMS, b, cx, 105, 33, colors={17: c})
    fig.text(p[1][0] - 10, p[1][1] + 9, "1", 13, c, weight="bold")
    fig.text(p[10][0] + 10, p[10][1] + 1, "4", 13, c, weight="bold")
    fig.text(cx, 22, name, 15, c, weight="bold")
    fig.text(p[9][0], 196, "reducing end", 13)
fig.line(10, 212, 650, 212, INK, 0.8)


def beads(points, c):
    """Discs as zero-length strokes with round caps: one path a colour keeps the file small."""
    d = "".join(f"M{x:.0f},{y:.0f}h0" for x, y in points)
    for col, w in ((c, 11.5), (PAPER, 8)):
        fig.raw(f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


# helix: six residues a turn
pts = [(35 + 5.6 * k, 300 - 24 * sin(2 * pi * k / 6 + 0.4)) for k in range(25)]
fig.path(pts, BLUE, 1.5)
beads(pts, BLUE)
fig.text(103, 240, "amylose", 14, BLUE, weight="bold")
fig.text(103, 372, "α-1,4 only:", 13)
fig.text(103, 390, "coils into a helix", 13)


def branch(x, y, a, n, depth):
    """A chain of n beads in direction a (degrees); it forks at the end."""
    q = [(x + 13 * k * cos(radians(a)), y - 13 * k * sin(radians(a))) for k in range(n + 1)]
    fig.path(q, GREEN, 1.5)
    if depth:
        for s in (1, -1):
            branch(*q[-1], a + s * (24 if depth == 2 else 25), 4 if depth == 2 else 3, depth - 1)
    tree.extend(q[1:])


tree = [(232, 303)]
branch(232, 303, 0, 4, 2)
beads(tree, GREEN)
fig.text(310, 240, "glycogen, amylopectin", 14, GREEN, weight="bold")
fig.text(310, 372, "α-1,4 chains, α-1,6 forks:", 13)
fig.text(310, 390, "one reducing end, many tips", 13)
for j in range(3):
    y = 270 + 33 * j
    fig.line(445, y, 627, y, RED, 1.5)
    for k in range(15):
        if j < 2 and k % 4 == 1:
            fig.line(445 + 13 * k, y + 8, 445 + 13 * k, y + 25, INK, 1.3, "3 3")
    beads([(445 + 13 * k, y) for k in range(15)], RED)
fig.text(536, 240, "cellulose", 14, RED, weight="bold")
fig.text(536, 372, "β-1,4 only: straight chains,", 13)
fig.text(536, 390, "hydrogen bonds (dashed) between", 13)
# the many short lines of the hashed bonds share one group, which keeps the file small
short = f' stroke="{INK}" stroke-width="1.4" stroke-linecap="round"'
hashes = [q.replace(short, "") for q in fig.parts if short in q]
fig.parts = [f'<g stroke="{INK}" stroke-width="1.4">', *hashes, "</g>"] + [q for q in fig.parts if short not in q]
fig.save(__file__)
