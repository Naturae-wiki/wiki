"""The log of a six-record example and the four items at the crash, after redo and after undo,
computed by running recovery. Used by databases/database-systems/write-ahead-logging-and-recovery."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, OCHRE, GREEN, PALE

LOG = [("T1", "A", 100, 70), ("T2", "C", 10, 15), ("T1", "B", 50, 80), ("T1", "commit"),
       ("T3", "A", 70, 60), ("T2", "D", 5, 6)]
DISK = {"A": 60, "B": 50, "C": 15, "D": 5}
done = {r[0] for r in LOG if r[1] == "commit"}

d = Diagram(800, 385)
W, X = 104, 70
d.text(8, 22, "log on disk, oldest record on the left", bold=True, anchor="start")
for i, r in enumerate(LOG):
    x = X + i * W
    win = r[0] in done
    d.box(x, 40, W, 62, f"{r[0]}\n" + ("commit" if r[1] == "commit" else f"{r[1]}: {r[2]} → {r[3]}"),
          fill=PALE["green"] if win else PALE["red"], size=14, bold=r[1] == "commit")
    d.text(x + W / 2, 116, i + 1, size=13)
end = X + 6 * W
d.line([(end + 8, 32), (end + 8, 112)], color=RED, lw=3)
d.text(end + 16, 72, "crash", color=RED, bold=True, anchor="start")

d.line([(X, 154), (end, 154)], color=BLUE, lw=2.5, arrow=True)
d.text(X + 3 * W, 142, "redo: every record, write the new value", color=BLUE, size=13)
d.line([(end, 190), (X, 190)], color=RED, lw=2.5, arrow=True, dash="7 4")
d.text(X + 3 * W, 178, "undo: records of T2 and T3, write the old value", color=RED, size=13)

data, stages = dict(DISK), [("disk at the crash", dict(DISK))]
for r in LOG:
    if r[1] != "commit":
        data[r[1]] = r[3]
stages.append(("after redo", dict(data)))
for r in reversed(LOG):
    if r[1] != "commit" and r[0] not in done:
        data[r[1]] = r[2]
stages.append(("after undo", dict(data)))
for k, (name, now) in enumerate(stages):
    x = 40 + k * 265
    d.text(x + 95, 226, name, bold=True, size=15)
    before = stages[k - 1][1] if k else now
    for j, (item, v) in enumerate(now.items()):
        y = 244 + j * 32
        new = v != before[item]
        d.box(x, y, 50, 32, item, fill=PALE["grey"])
        d.box(x + 50, y, 140, 32, f"{before[item]} → {v}" if new else v, fill=PALE["ochre"] if new else "#ffffff", bold=new)
    if k:
        d.line([(x - 70, 308), (x - 8, 308)], lw=2, arrow=True)
d.save(__file__)
