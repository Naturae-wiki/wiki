"""Memtable (capacity 3), two sorted runs and their compaction for seven writes, computed.
Used by databases/database-systems/log-structured-storage."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

WRITES = [("d", 1), ("a", 1), ("f", 1), ("a", 2), ("c", 1), ("d", None), ("f", 2)]
mem, runs = {}, []
for k, v in WRITES:
    mem[k] = v
    if len(mem) == 3:
        runs.append(sorted(mem.items()))
        mem = {}
merged = {}
for r in runs:
    merged.update(r)
newest = {k: i for i, r in enumerate(runs) for k, _ in r}


def row(x, y, items, fills):
    d.cells(x, y, [f"{k} = {v}" if v is not None else f"{k}: gone" for k, v in items], w=76, h=36, fills=fills)


d = Diagram(780, 340)
d.text(20, 40, "in memory", size=13, color=GREY, anchor="start")
d.text(20, 108, "on storage", size=13, color=GREY, anchor="start")
d.line([(20, 82), (440, 82)], color=GREY, dash="5 4", lw=1)
d.text(190, 48, "memtable", anchor="end", bold=True)
row(205, 30, mem.items(), {0: PALE["blue"]})
for i in (1, 0):
    y = 130 + 90 * (1 - i)
    d.text(190, y + 18, f"run {i + 1}", anchor="end", bold=True)
    row(205, y, runs[i], {j: PALE["green"] if newest[k] == i else PALE["grey"] for j, (k, _) in enumerate(runs[i])})
    d.text(319, y + 52, "replaced in a newer run: " + (", ".join(f"{k} = {v}" for k, v in runs[i] if newest[k] != i) or "nothing"), size=13)
d.line([(60, 130), (60, 250)], arrow=True)
d.text(60, 270, "search order", size=13)
d.line([(436, 150), (505, 184)], arrow=True)
d.line([(436, 236), (505, 200)], arrow=True)
d.text(626, 156, "after compaction", bold=True)
row(512, 174, [(k, v) for k, v in sorted(merged.items()) if v is not None], {i: PALE["green"] for i in range(3)})
d.text(626, 230, "d and its tombstone are gone", size=13)
d.text(390, 320, "writes: " + ", ".join(f"{k} = {v}" if v is not None else f"delete {k}" for k, v in WRITES), size=13)
d.save(__file__)
