"""The 128-byte heap of the worked example after each step: first fit with 8-byte headers, splitting and
coalescing, simulated here. Used by operating-systems/memory-and-storage/memory-allocation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, RED, PALE

heap = [[128, None]]


def malloc(name, n):
    need = (n + 8 + 7) // 8 * 8
    for i, (size, owner) in enumerate(heap):
        if owner is None and size >= need:
            if size - need >= 16:
                heap[i:i + 1] = [[need, name], [size - need, None]]
            else:
                heap[i][1] = name
            return True
    return False


def free(name):
    i = next(i for i, b in enumerate(heap) if b[1] == name)
    heap[i][1] = None
    for j in (i, i - 1):
        if 0 <= j < len(heap) - 1 and heap[j][1] is None and heap[j + 1][1] is None:
            heap[j][0] += heap.pop(j + 1)[0]


d = Diagram(720, 400)
X, S = 190, 4
steps = [("empty heap", None)]
for name, n in (("A", 24), ("B", 40), ("C", 16), ("D", 16)):
    steps.append((name, n))
y = 20


def draw(label, note=""):
    global y
    d.text(X - 14, y + 16, label, anchor="end")
    if note:
        d.text(X - 14, y + 33, note, anchor="end", size=12, color=RED)
    x = X
    for size, owner in heap:
        w = size * S
        d.box(x, y, w, 32, fill=PALE["blue"] if owner else "#ffffff", dash=None if owner else "5 4")
        d.text(x + w / 2 + (16 if owner else 0), y + 16, f"{owner or 'free'}  {size}", bold=bool(owner))
        if owner:
            d.box(x, y, 8 * S, 32, fill=GREY, lw=1)
        x += w
    y += 56


draw("one free block")
for name, n in steps[1:]:
    assert malloc(name, n)
draw("allocate A, B, C, D")
free("A")
draw("free A")
free("C")
assert not malloc("E", 40)
draw("free C", "E (40 bytes) fails")
free("B")
draw("free B: merged")
assert malloc("E", 40)
draw("allocate E: split")
for a in range(0, 129, 16):
    d.line([(X + a * S, y - 14), (X + a * S, y - 8)])
    d.text(X + a * S, y + 2, a, size=12)
d.text(X - 14, y + 2, "byte offset", size=12, anchor="end")
d.box(X, y + 20, 32, 16, fill=GREY, lw=1)
d.text(X + 40, y + 28, "header of an allocated block (8 bytes)", anchor="start", size=12)
d.save(__file__)
