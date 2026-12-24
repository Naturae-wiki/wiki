"""The three tapes of a universal Turing machine while it simulates the machine that adds one stroke, on the
input 11; the matching rule in the description is found by searching the string, as in the page's program.
Used by theory-of-computation/computability/universal-turing-machine."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

RULES = ["101101011011", "101011011011"]
prog = "00" + "00".join(RULES) + "00"
tape, state, head, rows = {0: "11", 1: "11"}, "1", 0, []
while True:
    key = "00" + state + "0" + tape.get(head, "1") + "0"
    at = prog.find(key) if state != "11" else -1
    used = None if at < 0 else sum(len(r) + 2 for r in RULES[:1]) <= at
    rows.append((state, head, dict(tape), used))
    if state == "11":
        break
    state, tape[head], move = prog[at + len(key):].split("0", 3)[:3]
    head += 1 if move == "11" else -1
d = Diagram(780, 62 + 66 * len(rows))
for x, s in ((60, "tape 1: description of M (never changed)"), (440, "tape 2: tape of M, coded"), (680, "tape 3: state")):
    d.text(x, 18, s, size=13, color=GREY, anchor="start")
d.text(8, 18, "step", size=13, color=GREY, anchor="start")
for i, (q, h, t, used) in enumerate(rows):
    y = 48 + 66 * i
    d.text(24, y + 15, i, bold=True)
    x = 60
    for k, r in enumerate(RULES):
        on = used is not None and int(used) == k
        d.box(x, y, 126, 30, r, size=15, mono=True, fill=PALE["ochre"] if on else "none",
              lw=3 if on else 1, stroke=INK if on else GREY, bold=on)
        if on:
            d.text(x + 63, y + 42, "matching rule", size=12)
        x += 126
        if k == 0:
            d.text(x + 15, y + 15, "00", size=15, mono=True)
            x += 30
    d.cells(440, y, [t.get(k, "1") for k in range(4)], w=44, h=30, size=15, mono=True)
    d.box(440 + 44 * h, y, 44, 30, lw=3.5, stroke=RED)
    d.text(440 + 44 * h + 22, y + 42, "head of M", size=12, color=RED)
    d.box(680, y, 44, 30, q, size=15, mono=True, fill=PALE["blue"])
    if q == "11":
        d.text(702, y + 42, "accept", size=12)
d.save(__file__)
print(rows)
