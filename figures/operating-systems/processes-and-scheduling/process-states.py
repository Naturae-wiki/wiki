"""State diagram of a process, and the simulated schedule of A (3 x 2 ms computing + 8 ms disc) and
B (20 ms computing) with A given priority. Page operating-systems/processes-and-scheduling/processes."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

d = Diagram(760, 290)
# states
for x, y, s, c in ((20, 60, "ready", "ochre"), (210, 60, "running", "green"), (115, 200, "blocked", "grey")):
    d.box(x, y, 90, 40, s, fill=PALE[c], r=12, bold=True)
d.line([(110, 70), (210, 70)], arrow=True)
d.text(160, 56, "dispatch", size=13)
d.line([(210, 92), (110, 92)], arrow=True)
d.text(160, 107, "preempt", size=13)
d.line([(250, 100), (195, 200)], arrow=True)
d.text(236, 156, "must wait", size=13, anchor="start")
d.line([(125, 200), (70, 100)], arrow=True)
d.text(84, 156, "event", size=13, anchor="end")

# schedule, simulated in steps of 1 ms
a, b, t, rows = [("cpu", 2), ("disc", 8)] * 3, 20, 0, {"A": [], "B": []}
while a or b:
    kind = a[0][0] if a else None
    rows["A"].append({"cpu": "R", "disc": "D", None: " "}[kind])
    if kind == "cpu" or not b:
        rows["B"].append("w" if b else " ")
    else:
        rows["B"].append("R")
        b -= 1
    if a:
        a[0] = (kind, a[0][1] - 1)
        if a[0][1] == 0:
            a.pop(0)
    t += 1
x0, u = 375, 12
for name, y in (("A", 70), ("B", 140)):
    d.text(x0 - 16, y + 18, name, bold=True, size=16)
    row, i = rows[name], 0
    while i < t:
        j = i
        while j < t and row[j] == row[i]:
            j += 1
        if row[i] in "RD":
            d.box(x0 + i * u, y, (j - i) * u, 36, "disc" if row[i] == "D" else "run" if j - i > 2 else "",
                  fill=PALE["green" if row[i] == "R" else "grey"], size=13)
        elif row[i] == "w":
            d.line([(x0 + i * u, y + 18), (x0 + j * u, y + 18)], dash="3 3")
        i = j
end_b = max(i for i, s in enumerate(rows["B"]) if s == "R") + 1
d.line([(x0, 205), (x0 + t * u, 205)])
for m in (0, 2, 10, 12, 20, 22, end_b, t):
    d.line([(x0 + m * u, 205), (x0 + m * u, 211)])
    d.text(x0 + m * u, 222, m, size=13)
d.text(x0 + t * u / 2, 246, "time (ms)", size=13)
d.box(x0 + 40, 262, 18, 14, "", fill=PALE["green"])
d.text(x0 + 64, 269, "on the processor", size=13, anchor="start")
d.box(x0 + 200, 262, 18, 14, "", fill=PALE["grey"])
d.text(x0 + 224, 269, "blocked", size=13, anchor="start")
d.text(160, 24, "States of a process", bold=True)
d.text(x0 + t * u / 2, 24, "A and B on one processor", bold=True)
d.save(__file__)
