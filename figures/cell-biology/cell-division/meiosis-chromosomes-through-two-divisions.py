"""Chromosomes of a 2n = 4 cell followed through meiosis, with one crossover per bivalent.

Every chromatid is a list of segments (length, parent); the crossover swaps the ends of two of them,
and the later cells are filled with the chromatids that the two divisions hand out.
Used by content/cell-biology/cell-division/meiosis.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

H, GAP = 7, 2                      # thickness of a chromatid, gap between sisters
LONG, SHORT = (58, 22, 40), (34, 22, 12)   # length, centromere, crossover position


def cross(a, b, x):
    """Exchange everything to the right of x."""
    (la, pa), (lb, pb) = a[0], b[0]
    return [(x, pa), (lb - x, pb)], [(x, pb), (la - x, pa)]


fig = Svg(660, 350, font=13)


def chromatid(x, y, segs):
    for n, parent in segs:
        fig.rect(x, y, n, H, fill=RED if parent == "M" else "#ffffff", stroke=RED if parent == "M" else BLUE, width=1.4)
        x += n


def chromosome(x, y, chroms, cen):
    """One or two sister chromatids and the centromere."""
    for k, c in enumerate(chroms):
        chromatid(x, y + k * (H + GAP), c)
    h = len(chroms) * H + (len(chroms) - 1) * GAP
    fig.rect(x + cen - 3, y - 1.5, 6, h + 3, fill=INK, stroke=INK, width=1, rx=3)


def cell(cx, cy, rx, ry):
    fig.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="1.5"/>')


def whole(kind, p):
    return [(kind[0], p)]


X = (88, 253, 418, 580)
top = 148
L, S = LONG, SHORT
# chromatids after the exchange between the inner pair; each keeps the name of the parent of its centromere,
# which decides the sister it stays with (the short chromosome is exchanged to the left of the centromere)
lm, lp = cross(whole(L, "M"), whole(L, "P"), L[2])
sm, sp = cross(whole(S, "P"), whole(S, "M"), S[2])
long_up, long_dn = [whole(L, "M"), lm], [lp, whole(L, "P")]
short_up, short_dn = [whole(S, "P"), sp], [sm, whole(S, "M")]

for x, a, b in zip(X, ("After replication", "Metaphase I", "After meiosis I", "After meiosis II"),
                   ("homologues apart", "homologues paired", "two cells", "four cells")):
    fig.text(x, 22, a, 14, weight="bold")
    fig.text(x, 40, b, 13)

cell(X[0], top, 72, 88)
chromosome(X[0] - 48, top - 48, [whole(L, "M")] * 2, L[1])
chromosome(X[0] - 8, top + 24, [whole(L, "P")] * 2, L[1])
chromosome(X[0] + 18, top - 14, [whole(S, "P")] * 2, S[1])
chromosome(X[0] - 48, top - 6, [whole(S, "M")] * 2, S[1])

cell(X[1], top, 72, 88)
xl, xs = X[1] - 58, X[1] + 18
h2 = 2 * H + GAP
for x, k, up, dn in ((xl, L, long_up, long_dn), (xs, S, short_up, short_dn)):
    chromosome(x, top - 5 - h2, up, k[1])
    chromosome(x, top + 5, dn, k[1])
    c = x + k[2]
    fig.line(c - 4, top - 5, c + 4, top + 5, INK, 1.8)
    fig.line(c + 4, top - 5, c - 4, top + 5, INK, 1.8)
    m = x + k[1]
    fig.arrow(m, top - 5 - h2 - 6, m, top - 62)
    fig.arrow(m, top + 5 + h2 + 6, m, top + 62)

for cy, lo, sh in ((top - 48, long_up, short_up), (top + 48, long_dn, short_dn)):
    cell(X[2], cy, 66, 36)
    chromosome(X[2] - 52, cy - h2 / 2, lo, L[1])
    chromosome(X[2] + 14, cy - h2 / 2, sh, S[1])

for i, (lo, sh) in enumerate(zip(long_up + long_dn, short_up + short_dn)):
    cy = top - 69 + 46 * i
    cell(X[3], cy, 64, 19)
    chromosome(X[3] - 50, cy - H / 2, [lo], L[1])
    chromosome(X[3] + 14, cy - H / 2, [sh], S[1])

for a, b in zip(X, X[1:]):
    fig.arrow(a + 77, top, b - (77 if b != X[3] else 69), top)

fig.line(16, 254, 644, 254, INK, 0.8)
rows = [("chromosomes per cell", (4, 4, 2, 2)), ("DNA per cell", ("4C", "4C", "2C", "1C"))]
for r, (name, vals) in enumerate(rows):
    y = 275 + 22 * r
    for x, v in zip(X, vals):
        fig.text(x, y, f"{v} chromosomes" if r == 0 else f"{v} of DNA")
fig.line(16, 311, 644, 311, INK, 0.8)
y = 334
chromatid(24, y - 8, [(30, "M")]); fig.text(62, y, "maternal (filled)", anchor="start")
chromatid(196, y - 8, [(30, "P")]); fig.text(234, y, "paternal (outlined)", anchor="start")
fig.rect(383, y - 11, 6, 13, fill=INK, rx=3); fig.text(397, y, "centromere", anchor="start")
fig.line(496, y - 10, 504, y, INK, 1.8); fig.line(504, y - 10, 496, y, INK, 1.8)
fig.text(514, y, "crossover (chiasma)", anchor="start")
fig.save(__file__)
