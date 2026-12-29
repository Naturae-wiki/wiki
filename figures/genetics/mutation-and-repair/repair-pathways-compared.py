"""Five repair pathways in the same three stages: damage, what is removed or prepared, result.

Schematic, not to scale. New DNA is a thicker line, so that it does not depend on colour.
Used by content/genetics/mutation-and-repair/dna-repair.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

N, STEP, GAP = 12, 11, 16          # base pairs drawn, their spacing, distance between strands
COLS = (150, 326, 502)
fig = Svg(660, 520, font=14)


def strand(x, y, spans, color=INK, width=2.2, dash=None):
    d = "".join(f"M{x + a * STEP:g},{y}h{(b - a) * STEP:g}" for a, b in spans)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    fig.raw(f'<path d="{d}" stroke="{color}" stroke-width="{width}"{da}/>')


def pairs(x, y, idx, color=INK):
    d = "".join(f"M{x + (i + 0.5) * STEP:g},{y + 2}v{GAP - 4}" for i in idx)
    fig.raw(f'<path d="{d}" stroke="{color}" stroke-width="1.1"/>')


def mark(x, y, i, s):
    fig.text(x + (i + 0.5) * STEP, y - 6, s, 14, RED, weight="bold")


def duplex(x, y, gap=None, new=False, skip=()):
    """Duplex with its upper strand open over gap=(a, b); new=True fills the gap with new DNA."""
    a, b = gap or (N, N)
    strand(x, y, [s for s in ((0, a), (b, N)) if s[0] < s[1]])
    strand(x, y + GAP, [(0, N)])
    pairs(x, y, [i for i in range(N) if (new or not a <= i < b) and i not in skip])
    if new:
        strand(x, y, [(a, b)], BLUE, 5.5)


for x, s in zip(COLS, ("Damage", "Removed or prepared", "After repair")):
    fig.text(x + N * STEP / 2, 24, s, weight="bold")

ROWS = (("Mismatch", "repair", "×", 5, (2, 10)), ("Base excision", "repair", "U", 5, (5, 6)),
        ("Nucleotide", "excision repair", "TT", 5, (3, 9)))
y = 72
for l1, l2, sym, i, gap in ROWS:
    fig.text(12, y + 4, l1, 14, anchor="start", weight="bold")
    fig.text(12, y + 21, l2, 14, anchor="start", weight="bold")
    duplex(COLS[0], y, skip=(i,) if sym != "TT" else (5, 6))
    mark(COLS[0], y, i if sym != "TT" else 5.5, sym)
    duplex(COLS[1], y, gap)
    duplex(COLS[2], y, gap, new=True)
    y += 78


def broken(x, y, left, right):
    """left, right: (end of upper strand, end of lower strand) at the break."""
    strand(x, y, [(0, left[0]), (right[0], N)])
    strand(x, y + GAP, [(0, left[1]), (right[1], N)])
    pairs(x, y, [i for i in range(N) if i < min(left) or i + 0.5 >= max(right)])


y += 4
fig.text(12, y + 4, "End joining", 14, anchor="start", weight="bold")
broken(COLS[0], y, (5.5, 5.5), (6.5, 6.5))
broken(COLS[1], y, (5, 5), (7, 7))
fig.text(COLS[1] + 6 * STEP, y - 10, "ends trimmed", 13)
x = COLS[2] + STEP
strand(x, y, [(0, 10)])
strand(x, y + GAP, [(0, 10)])
pairs(x, y, range(10))
fig.line(x + 5 * STEP, y - 5, x + 5 * STEP, y + GAP + 5, RED, 1.6, "3 3")
fig.text(x + 5 * STEP, y - 10, "pairs lost", 13, RED)

y += 82
fig.text(12, y + 4, "Homologous", 14, anchor="start", weight="bold")
fig.text(12, y + 21, "recombination", 14, anchor="start", weight="bold")
broken(COLS[0], y, (5.5, 5.5), (6.5, 6.5))
broken(COLS[1], y, (5, 2), (10, 7))
strand(COLS[2], y, [(0, 5), (10, N)])
strand(COLS[2], y, [(5, 10)], BLUE, 5.5)
strand(COLS[2], y + GAP, [(0, 2), (7, N)])
strand(COLS[2], y + GAP, [(2, 7)], BLUE, 5.5)
pairs(COLS[2], y, range(N))
fig.text(COLS[1] + 6 * STEP, y - 10, "3′ ends exposed", 13)
fig.text(12, y + 62, "sister chromatid", 13, anchor="start")
for x in COLS:
    duplex(x, y + 48)
for x in COLS[1:]:
    for yy in (72, 150, 228, 310, 392):
        fig.arrow(x - 36, yy + 8, x - 10, yy + 8)
fig.line(150, 500, 200, 500, BLUE, 5.5)
fig.text(212, 505, "new DNA, copied from an intact strand", 13, anchor="start")
fig.save(__file__)
