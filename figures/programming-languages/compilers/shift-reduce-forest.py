"""The stack of a shift-reduce parser on 8 - 2 * 3, drawn as a row of partial parse trees after each
of the ten moves. The moves come from the parsing table of the page.
Used by programming-languages/compilers/parsing."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, GREY

RULES = {1: ("E", 3), 2: ("E", 1), 3: ("T", 3), 4: ("T", 1)}
SHOW = {1: "E → E - T", 2: "E → T", 3: "T → T * n", 4: "T → n"}
ACTION = {(0, "n"): 3, (4, "n"): 3, (5, "n"): 7, (1, "-"): 4, (2, "*"): 5, (6, "*"): 5}
for s, r, look in ((2, 2, "-$"), (3, 4, "-*$"), (6, 1, "-$"), (7, 3, "-*$")):
    ACTION.update({(s, a): -r for a in look})
GOTO = {(0, "E"): 1, (0, "T"): 2, (4, "T"): 6}

tokens = ["8", "-", "2", "*", "3", "$"]
states, trees, pos, count, snaps = [0], [], 0, 0, []
while True:
    a = "n" if tokens[pos].isdigit() else tokens[pos]
    if (states[-1], a) == (1, "$"):
        break
    act = ACTION[states[-1], a]
    if act > 0:
        trees = trees + [(tokens[pos], [], count)]
        states.append(act)
        what, count, pos = f"shift {tokens[pos]}", count + 1, pos + 1
    else:
        head, k = RULES[-act]
        trees = trees[:-k] + [(head, trees[-k:], None)]
        states = states[:-k]
        states.append(GOTO[states[-1], head])
        what = SHOW[-act]
    snaps.append((what, trees, tokens[pos:-1]))

PW, PH, DX, DY = 156, 218, 28, 34
d = Diagram(5 * PW, 2 * PH)


def height(t):
    return 1 + max(map(height, t[1])) if t[1] else 0


for m, (what, forest, rest) in enumerate(snaps):
    ox, oy = (m % 5) * PW, (m // 5) * PH
    d.box(ox + 3, oy + 3, PW - 6, PH - 6, stroke=GREY, lw=1)
    d.text(ox + PW / 2, oy + 18, f"{m + 1}. {what}", bold=True, size=13)
    base = oy + PH - 24

    def draw(t, root):
        label, kids, leaf = t
        y = base - height(t) * DY
        spots = [draw(k, False) for k in kids]
        x = ox + 22 + leaf * DX if not kids else (spots[0][0] + spots[-1][0]) / 2
        for q in spots:
            d.line([(x, y), q], lw=1.2)
        d.node(x, y, label, r=11, size=13, lw=2.4 if root else 1, bold=root,
               fill=PALE["blue"] if root else "#ffffff")
        return x, y

    for t in forest:
        draw(t, True)
    for k, tok in enumerate(rest):
        d.text(ox + 22 + (count - len(rest) + k) * DX, base, tok, size=13, color=GREY)
d.save(__file__)
