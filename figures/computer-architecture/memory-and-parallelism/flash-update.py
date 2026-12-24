"""Out-of-place update and garbage collection in a flash device with blocks of four pages; the states are
produced by a small simulation. Page computer-architecture/memory-and-parallelism/storage-devices."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, GREY

flash = [["A", "B", "C", "D"], [None] * 4]
stale, writes, states = set(), 0, []


def write(name):                       # append to the first erased page, retire the old version
    global writes
    for b, i in [(b, i) for b in range(2) for i in range(4)]:
        if flash[b][i] and flash[b][i][0] == name[0]:
            stale.add((b, i))
    b, i = next((b, i) for b in (1, 0) for i in range(4) if flash[b][i] is None)
    flash[b][i] = name
    writes += 1


def snap():
    states.append(([r[:] for r in flash], set(stale), writes))


snap()
for n in ("A2", "B2", "C2"):
    write(n)
snap()
write("D")                             # garbage collection: copy the valid page, erase block 0
flash[0] = [None] * 4
stale = {p for p in stale if p[0] != 0}
snap()

d = Diagram(690, 290)
titles = ["1. Four pages stored", "2. A, B, C rewritten", "3. D moved, block 0 erased"]
for k, ((blocks, old, n), t) in enumerate(zip(states, titles)):
    x = 60 + 212 * k
    d.text(x + 90, 26, t, bold=True)
    for b in range(2):
        y = 58 + 82 * b
        for i, v in enumerate(blocks[b]):
            f = "#ffffff" if v is None else PALE["grey"] if (b, i) in old else PALE["green"]
            d.box(x + 45 * i, y, 45, 42, v or "", fill=f, dash="4 3" if v is None else None, size=15)
            if (b, i) in old:
                d.line([(x + 45 * i + 6, y + 48), (x + 45 * i + 39, y + 48)])
                d.text(x + 45 * i + 22, y + 58, "stale", size=12)
    d.text(x + 90, 212, f"page writes so far: {n}", size=13)
for b in range(2):
    d.text(8, 79 + 82 * b, f"block {b}", size=13, anchor="start")
for x, f, dash, s in ((120, PALE["green"], None, "valid"), (250, PALE["grey"], None, "stale (old version)"), (460, "#ffffff", "4 3", "erased, can be written")):
    d.box(x, 245, 22, 20, "", fill=f, dash=dash)
    d.text(x + 30, 255, s, size=13, anchor="start")
d.save(__file__)
