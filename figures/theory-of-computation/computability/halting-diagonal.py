"""Halting table of six small while-programs on inputs 0 to 5, each outcome computed by running the
program until it stops or repeats a value, with the flipped diagonal below.
Used by theory-of-computation/computability/halting-problem."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

programs = [("stop", lambda n: False, lambda n: n),
            ("while True: pass", lambda n: True, lambda n: n),
            ("while n % 2 == 1: pass", lambda n: n % 2 == 1, lambda n: n),
            ("while n != 3: n = (n + 1) % 6", lambda n: n != 3, lambda n: (n + 1) % 6),
            ("while n > 2: n = 7 - n", lambda n: n > 2, lambda n: 7 - n),
            ("while n != 1: n = n*n % 6", lambda n: n != 1, lambda n: n * n % 6)]


def halts(cond, step, n):
    seen = set()
    while cond(n):
        if n in seen:
            return False
        seen.add(n)
        n = step(n)
    return True


table = [[halts(c, s, n) for n in range(6)] for _, c, s in programs]
for row in table:
    print(row)
word = lambda b: "stops" if b else "loops"
d = Diagram(740, 372)
X, Y, W, H = 330, 60, 62, 34
d.text(X + 3 * W, 16, "input", size=13, color=GREY)
d.text(20, 42, "program", size=13, color=GREY, anchor="start")
for j in range(6):
    d.text(X + (j + .5) * W, 42, j, bold=True)
for i, (src, _, _) in enumerate(programs):
    y = Y + i * H
    d.text(20, y + H / 2, i, anchor="start", bold=True)
    d.text(44, y + H / 2, src, size=13, anchor="start", mono=True)
    for j in range(6):
        d.box(X + j * W, y, W, H, word(table[i][j]), size=13, stroke=GREY, lw=1,
              fill=PALE["ochre"] if i == j else "#ffffff", bold=i == j)
for i in range(6):
    d.box(X + i * W, Y + i * H, W, H, lw=3)
y = Y + 6 * H + 46
d.line([(X + 3 * W, Y + 6 * H + 8), (X + 3 * W, y - 8)], arrow=True)
d.text(X + 3 * W + 12, y - 22, "flip the diagonal", size=13, anchor="start")
d.text(20, y + H / 2, "D", anchor="start", bold=True)
d.text(44, y + H / 2, "does the opposite", size=13, anchor="start")
for i in range(6):
    d.box(X + i * W, y, W, H, word(not table[i][i]), fill=PALE["blue"], size=13, bold=True, lw=1.5)
d.save(__file__)
