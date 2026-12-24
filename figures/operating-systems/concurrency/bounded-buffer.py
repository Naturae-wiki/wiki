"""Successive states of a bounded buffer with two places and its two counting semaphores, produced by simulating a given
order of put and get. Page operating-systems/concurrency/semaphores-and-monitors."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, RED, BLUE, GREY

N = 2
free, items, slots, head, tail, made = N, 0, [""] * N, 0, 0, 0
rows, waiting = [("start", "", free, items, list(slots))], None


def put():
    global free, items, tail, made
    free -= 1
    made += 1
    slots[tail] = made
    tail = (tail + 1) % N
    items += 1


def get():
    global free, items, head
    items -= 1
    v, slots[head] = slots[head], ""
    head = (head + 1) % N
    free += 1
    return v


for op in "PPPCCCCP":
    note = ""
    if op == "P" and free == 0:
        waiting, note = "P", "free is 0: producer waits"
    elif op == "C" and items == 0:
        waiting, note = "C", "items is 0: consumer waits"
    elif op == "P":
        put()
        note = f"producer puts {made}"
    else:
        note = f"consumer takes {get()}"
    rows.append((op, note, free, items, list(slots)))
    if waiting and op != waiting:
        if waiting == "P":
            put()
            note = f"producer wakes, puts {made}"
        else:
            note = f"consumer wakes, takes {get()}"
        rows.append((waiting, note, free, items, list(slots)))
        waiting = None
print(*rows, sep="\n")

d = Diagram(660, 60 + 31 * len(rows))
for x, s in ((36, "step"), (170, "event"), (365, "buffer"), (480, "free"), (570, "items"), ):
    d.text(x, 20, s, size=13, bold=True)
for i, (who, note, f, it, sl) in enumerate(rows):
    y = 48 + i * 31
    wait = "waits" in note
    if wait:
        d.box(8, y - 14, 644, 28, fill=PALE["red"], stroke=PALE["red"])
    d.text(36, y, i, size=13)
    d.text(70, y, note or "empty buffer", size=13, anchor="start", color=BLUE if who == "P" else RED if who == "C" else GREY)
    d.cells(337, y - 12, sl, w=28, h=24, fills={k: PALE["ochre"] for k in range(N) if sl[k] != ""}, size=13)
    for x, v in ((480, f), (570, it)):
        d.text(x, y, v, size=14, bold=v == 0)
d.save(__file__)
