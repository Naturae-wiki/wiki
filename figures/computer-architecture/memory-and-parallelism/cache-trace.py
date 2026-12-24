"""Contents of a direct-mapped and a two-way LRU cache of four 16-byte blocks during eight reads.
Used by computer-architecture/memory-and-parallelism/cache-memory."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

READS = [0x100, 0x104, 0x140, 0x100, 0x110, 0x140, 0x118, 0x100]


def trace(sets, ways):
    """For each read: is it a hit, which place was used, and the contents of all the places."""
    cells, used, out = [None] * (sets * ways), [-1] * (sets * ways), []
    for t, a in enumerate(READS):
        block = a >> 4
        places = range(block % sets * ways, (block % sets + 1) * ways)
        hit = next((p for p in places if cells[p] == block), None)
        p = hit if hit is not None else min(places, key=lambda q: used[q])
        cells[p], used[p] = block, t
        out.append((hit is not None, p, cells[:]))
    return out


d = Diagram(760, 390)
CW, RH, Y0 = 62, 30, 88
d.text(48, 66, "address", size=13, bold=True); d.text(116, 66, "block", size=13, bold=True)
for r, a in enumerate(READS):
    y = Y0 + r * RH + RH / 2
    d.text(48, y, f"{a:03X}", size=14, mono=True)
    d.text(116, y, a >> 4, size=14)
for x0, title, sets, ways in ((165, "direct mapped: 4 sets of 1", 4, 1), (465, "two-way: 2 sets of 2", 2, 2)):
    d.text(x0 + 2 * CW, 20, title, bold=True, size=15)
    for s in range(sets):
        d.text(x0 + (s + 0.5) * ways * CW, 66, f"set {s}", size=13)
    rows = trace(sets, ways)
    for r, (hit, p, cells) in enumerate(rows):
        y = Y0 + r * RH
        for i, c in enumerate(cells):
            fill = "#ffffff" if i != p else PALE["green"] if hit else PALE["red"]
            d.box(x0 + i * CW, y, CW, RH, "" if c is None else c, fill=fill, lw=0.8, size=14, bold=i == p)
    for s in range(sets):
        d.box(x0 + s * ways * CW, Y0, ways * CW, RH * len(rows), lw=2.2)
    for r, (hit, p, cells) in enumerate(rows):
        d.text(x0 + 4 * CW + 8, Y0 + (r + 0.5) * RH, "hit" if hit else "miss", size=13, anchor="start", bold=hit)
    d.text(x0 + 2 * CW, Y0 + len(rows) * RH + 20, f"{sum(h for h, *_ in rows)} hits, {sum(not h for h, *_ in rows)} misses",
           size=14)
d.text(380, 376, "bold number in a shaded place: the block just read", size=12)
d.save(__file__)
