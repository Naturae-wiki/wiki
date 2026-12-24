"""A Turing machine carrying out a two-register program (add r2 to r1). The transition table is generated
from the program and run; one row per register instruction, with the number of Turing machine steps.
Used by theory-of-computation/computability/church-turing-thesis."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREEN, GREY, PALE

# 0: if r2 = 0 go to 2, else subtract 1 from r2 and go to 1;  1: add 1 to r1 and go to 0;  2: halt
PROG = {0: ("dec", 2, 1, 2), 1: ("inc", 1, 0)}
REGS = 2


def step(state, x):
    """The transition function: (new state, symbol to write, move). '_' is blank."""
    kind, pc = state[:2]
    if kind == "go":                          # return to the left end, then start instruction pc
        if x != "$":
            return state, x, -1
        op, k = PROG[pc][:2]
        return (("inc", pc, k) if op == "inc" else ("test", pc, k - 1)), x, 1
    if kind == "inc":                         # find the end of register k, make room by shifting right
        c = state[2] - (x == "#")
        return (("carry", pc, "#"), "1", 1) if c == 0 else (("inc", pc, c), x, 1)
    if kind == "carry":
        return (("go", PROG[pc][2]), state[2], -1) if x == "_" else (("carry", pc, x), state[2], 1)
    if kind == "test":
        if state[2] == 0:
            return (("go", PROG[pc][3]), x, -1) if x == "#" else (("end", pc), x, 1)
        return ("test", pc, state[2] - (x == "#")), x, 1
    if kind == "end":                         # run to the first blank, then shift left
        return (("pull", pc, "_", REGS - PROG[pc][1] + 1), x, -1) if x == "_" else (state, x, 1)
    carry, c = state[2:]
    return (("go", PROG[pc][2]), carry, -1) if c == 0 else (("pull", pc, x, c - (x == "#")), carry, -1)


r1, r2 = 1, 2
tape = dict(enumerate("$" + "1" * r1 + "#" + "1" * r2 + "#"))
state, pos, n, last, used = ("go", 0), 0, 0, 0, []
rows = [(0, "".join(tape[i] for i in sorted(tape)), 0)]
while not (state == ("go", 2) and pos == 0):
    state, tape[pos], mv = step(state, tape.get(pos, "_"))
    pos, n = pos + mv, n + 1
    if state[0] == "go" and pos == 0:
        rows.append((state[1], "".join(tape[i] for i in sorted(tape)).rstrip("_"), n - last))
        last = n
print(rows, n)
d = Diagram(760, 74 + 46 * len(rows))
X = 235
for x, s, a in ((20, "next instruction", "start"), (X, "tape", "start"), (530, "registers", "start"),
                (740, "steps to get here", "end")):
    d.text(x, 18, s, size=13, color=GREY, anchor=a)
NAME = {0: "0: r2 − 1, or to 2 if 0", 1: "1: r1 + 1", 2: "2: halt"}
for i, (pc, t, k) in enumerate(rows):
    y = 38 + 46 * i
    d.text(20, y + 16, NAME[pc], anchor="start", bold=True)
    col, part = {}, 0
    for j, c in enumerate(t):
        if c == "1":
            col[j] = PALE["blue"] if part == 0 else PALE["ochre"]
        part += c == "#"
    d.cells(X, y, list(t.ljust(7, "_").replace("_", " ")), w=36, h=32, fills=col, size=16)
    d.text(530, y + 16, f"r1 = {t.split('#')[0].count('1')}, r2 = {t.split('#')[1].count('1')}", anchor="start")
    d.text(740, y + 16, k if i else "", anchor="end")
d.text(20, 38 + 46 * len(rows) + 14, "$ marks the left end, each # ends one register. The head is on $ in every row shown.",
       size=13, color=GREY, anchor="start")
d.save(__file__)
