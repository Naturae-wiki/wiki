"""Eight accesses by three cores to one block under the MESI protocol: states, values, memory, bus traffic.
Used by computer-architecture/memory-and-parallelism/multicore-processors-and-cache-coherence."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

ACCESSES = [(0, "read"), (0, 6), (1, "read"), (1, 7), (0, "read"), (2, "read"), (2, 8), (0, 9)]
FILL = {"M": PALE["red"], "E": PALE["ochre"], "S": PALE["blue"], "I": "#ffffff"}

state, value, memory = ["I"] * 3, [None] * 3, 5


def access(core, what):
    """Apply one access and return the name of the bus transaction, if any."""
    global memory
    others = [c for c in range(3) if c != core]
    message = "none"
    if state[core] == "I":
        message = "read" if what == "read" else "read, invalidate"
        for c in others:
            if state[c] == "M":
                memory = value[c]
            if state[c] != "I":
                state[c] = "S"
        value[core] = memory
        state[core] = "S" if any(state[c] == "S" for c in others) else "E"
    elif state[core] == "S" and what != "read":
        message = "invalidate"
    if what != "read":
        for c in others:
            state[c] = "I"
        state[core], value[core] = "M", what
    return message


d = Diagram(720, 372)
COLS = [100, 222, 312, 402, 510, 632]
for x, s in zip(COLS, ["access", "core 0", "core 1", "core 2", "memory", "bus request"]):
    d.text(x, 22, s, size=13, bold=True)
rows = [("start", "")] + [(f"core {c} " + ("reads" if w == "read" else f"writes {w}"), (c, w)) for c, w in ACCESSES]
for r, (label, step) in enumerate(rows):
    y = 40 + r * 36
    message = access(*step) if step else ""
    d.text(COLS[0], y + 15, label, size=13)
    for c in range(3):
        s = state[c]
        d.box(COLS[1 + c] - 36, y, 72, 30, s if s == "I" else f"{s}   {value[c]}", fill=FILL[s],
              bold=bool(step) and step[0] == c)
    d.box(COLS[4] - 26, y, 52, 30, memory, fill=PALE["grey"])
    d.text(COLS[5], y + 15, message, size=13)
d.save(__file__)
