"""Four chromatids of a bivalent with zero, one or two crossovers between genes A and B, and the
products computed by following each strand; recombinant products are counted.

Used by content/genetics/classical-genetics/linkage-and-recombination.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED

TAN = "#e3c48f"
fig = Svg(660, 372)
LEN, GAP = 78, 26
boxes, letters = [], []                          # grouped at the end, so the file stays small


def segment(x, y, w, h):
    boxes.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="12" fill="{TAN if h == 0 else "#fff"}"/>')


def allele(x, y, a, new=False):
    style = f' fill="{RED}" font-weight="bold"' if new else ""
    letters.append(f'<text x="{x:.0f}" y="{y}"{style}>{a}</text>')


cases = [("No crossover", "", []), ("One", "crossover", [(1, 2)]),
         ("Two, on the same", "two strands", [(1, 2), (1, 2)]),
         ("Two, on three", "strands", [(1, 2), (0, 2)]),
         ("Two, on four", "strands", [(1, 2), (0, 3)])]
fig.text(330, 72, "The four chromatids and their exchanges", 13, italic=True)
fig.text(330, 218, "The four products", 13, italic=True)
for c, (t1, t2, xo) in enumerate(cases):
    cx = 66 + 132 * c
    x0 = cx - LEN / 2
    fig.text(cx, 22, t1, 14, weight="bold")
    fig.text(cx, 40, t2, 14, weight="bold")
    cuts = [x0 + LEN * (k + 1) / (len(xo) + 1) for k in range(len(xo))]
    edges = [x0] + cuts + [x0 + LEN]
    where = [0, 1, 2, 3]                        # chromatid on which each product is running
    pieces = [[c // 2] for c in where]          # homologue of each piece: chromatids 0, 1 or 2, 3
    for i, j in xo:                             # each product meeting an exchange changes chromatid
        where = [{i: j, j: i}.get(c, c) for c in where]
        for s in range(4):
            pieces[s].append(where[s] // 2)
    rec = 0
    for s in range(4):
        y = 92 + GAP * s
        h = 0 if s < 2 else 1
        segment(x0, y - 6, LEN, h)
        allele(x0 - 11, y + 5, "Aa"[h])
        allele(x0 + LEN + 11, y + 5, "Bb"[h])
        y = 238 + GAP * s
        for k, p in enumerate(pieces[s]):
            segment(edges[k], y - 6, edges[k + 1] - edges[k], p)
        new = pieces[s][0] != pieces[s][-1]
        rec += new
        for x, a in ((x0 - 11, "Aa"[pieces[s][0]]), (x0 + LEN + 11, "Bb"[pieces[s][-1]])):
            allele(x, y + 5, a, new)
    for x, (i, j) in zip(cuts, xo):
        fig.line(x, 92 + GAP * i, x, 92 + GAP * j, RED, 2.2)
        for s in (i, j):
            fig.circle(x, 92 + GAP * s, 3.5, RED, RED)
    fig.text(cx, 346, f"{rec} of 4", 15, weight="bold")
    fig.text(cx, 363, "recombinant", 13)
fig.parts.insert(0, f'<g stroke="{INK}" stroke-width="1.2">' + "".join(boxes) + "</g>")
fig.raw(f'<g font-size="14" fill="{INK}" text-anchor="middle">' + "".join(letters) + "</g>")
fig.save(__file__)
