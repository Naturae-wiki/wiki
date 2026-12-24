"""Cycle-by-cycle chart of one pass of the array-sum loop on a five-stage pipeline with forwarding, in the
original and in the reordered version; the timing is computed from the hazard rules.
Used by computer-architecture/processors/pipelining."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

LW, ADD = ("lw x13, 0(x10)", "x13", ["x10"]), ("add x12, x12, x13", "x12", ["x12", "x13"])
A10, A11 = ("addi x10, x10, 4", "x10", ["x10"]), ("addi x11, x11, −1", "x11", ["x11"])
BNE = ("bne x11, x0, loop", None, ["x11"])
FILL = {"IF": PALE["grey"], "ID": PALE["ochre"], "EX": PALE["blue"], "MEM": PALE["green"], "WB": "#ffffff"}


def schedule(prog):
    """Rows of {cycle: stage}; EX of each instruction waits for its sources and for a taken branch."""
    rows, ready, prev_ex, prev_id, target = [], {}, 2, 1, 0
    for text, dest, srcs in prog:
        if target:
            fetch, decode = target, target + 1
        else:
            fetch, decode = prev_id, prev_ex
        ex = max([decode + 1] + [ready.get(s, 0) for s in srcs])
        row = {c: "IF" for c in range(fetch, decode)}
        row.update({c: "ID" for c in range(decode, ex)})
        row.update({ex: "EX", ex + 1: "MEM", ex + 2: "WB"})
        rows.append((text, row, ex - decode - 1))
        if dest:
            ready[dest] = ex + (2 if text.startswith("lw") else 1)
        target = ex + 1 if text.startswith("bne") else 0
        prev_id, prev_ex = decode, ex
    return rows


d = Diagram(760, 480)
X, W, H = 176, 43, 25


def chart(y, title, prog):
    rows = schedule(prog + [LW])
    d.text(16, y, title, bold=True, anchor="start")
    for c in range(1, 14):
        d.text(X + (c - .5) * W, y + 24, c, size=12, color=GREY)
    ex = [next(c for c, s in r.items() if s == "EX") for _, r, _ in rows]
    for i, (text, row, stall) in enumerate(rows):
        yy = y + 36 + i * H
        d.text(16, yy + H / 2, text, size=12, anchor="start", mono=True)
        dup = False
        for c, s in row.items():
            again = s in ("IF", "ID") and row.get(c - 1) == s
            d.box(X + (c - 1) * W, yy, W, H, "wait" if again else s, fill="#ffffff" if again else FILL[s],
                  dash="4 3" if again else None, size=13, color=RED if again else INK)
        if i == len(rows) - 1:
            f = min(row)
            d.line([(X + (f - 3) * W + 4, yy + H / 2), (X + (f - 1) * W - 3, yy + H / 2)], arrow=True, color=RED)
            d.text(X + (f - 3) * W - 4, yy + H / 2, "2 cycles lost to the branch", size=12, color=RED, anchor="end")
    return min(rows[-1][1]) - min(rows[0][1])


p1 = chart(20, "(a) original order: 8 cycles from one pass to the next", [LW, ADD, A10, A11, BNE])
p2 = chart(256, "(b) reordered: 7 cycles", [LW, A10, ADD, A11, BNE])
assert (p1, p2) == (8, 7), (p1, p2)
d.save(__file__)
