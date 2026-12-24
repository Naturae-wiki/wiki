"""Six instructions on a two-wide processor: in order, out of order without renaming, out of order with renaming.
Used by computer-architecture/processors/out-of-order-execution."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

PROGRAM = [("lw x1, 0(x10)", "x1", ["x10"], 3), ("add x2, x1, x5", "x2", ["x1", "x5"], 1),
           ("lw x1, 4(x10)", "x1", ["x10"], 3), ("add x3, x1, x5", "x3", ["x1", "x5"], 1),
           ("lw x1, 8(x10)", "x1", ["x10"], 3), ("add x4, x1, x5", "x4", ["x1", "x5"], 1)]
WIDTH = 2


def schedule(out_of_order, renaming):
    """Start cycle of each instruction; WIDTH enter the window and at most WIDTH start per cycle."""
    start, cycle = {}, 0
    while len(start) < len(PROGRAM):
        cycle += 1
        finished = {j for j in start if start[j] + PROGRAM[j][3] <= cycle}
        begun = 0
        for i, (_, dest, sources, _) in enumerate(PROGRAM[:WIDTH * cycle]):
            if i in start:
                continue
            if begun == WIDTH:
                break
            producers = [max((j for j in range(i) if PROGRAM[j][1] == s), default=None) for s in sources]
            ready = all(j is None or j in finished for j in producers)
            if not renaming:
                ready &= all(j in start or dest not in PROGRAM[j][2] for j in range(i))
                ready &= all(j in finished or PROGRAM[j][1] != dest for j in range(i))
            if ready:
                start[i] = cycle
                begun += 1
            elif not out_of_order:
                break
    return start


d = Diagram(760, 540)
X, W, H = 190, 48, 20
for p, (title, *mode) in enumerate([("In order", False, False), ("Out of order, without renaming", True, False),
                                    ("Out of order, with renaming", True, True)]):
    top, start = 34 + p * 164, schedule(*mode)
    last = max(start[i] + PROGRAM[i][3] - 1 for i in start)
    d.text(X, top - 14, f"{title}: {last} cycles", size=14, bold=True, anchor="start")
    for c in range(11):
        d.line([(X + c * W, top), (X + c * W, top + 6 * H)], color="#d6d1ca", lw=1)
    for i, (text, _, _, latency) in enumerate(PROGRAM):
        y = top + i * H
        d.text(X - 12, y + H / 2, text, size=13, anchor="end", mono=True)
        d.box(X + (start[i] - 1) * W, y + 2, latency * W, H - 4, "load" if latency > 1 else "add", size=12,
              fill=PALE["blue" if latency > 1 else "ochre"])
for c in range(1, 11):
    d.text(X + (c - .5) * W, 495, c, size=12)
d.text(X + 5 * W, 520, "clock cycle", size=13)
d.save(__file__)
