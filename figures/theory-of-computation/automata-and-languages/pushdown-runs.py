"""State diagram of a pushdown automaton for a^n b^n with its run on aabb, and the run of the one-variable
grammar machine for S -> aSb | (empty) on the same word; both runs are computed.
Used by theory-of-computation/automata-and-languages/pushdown-automata."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

E = ""
# (state, read, pop, push, new state)
COUNT = [("s", E, E, "Z", "p"), ("p", "a", E, "A", "p"), ("p", E, E, E, "q"),
         ("q", "b", "A", E, "q"), ("q", E, "Z", E, "f")]
GRAMMAR = [("m", E, "S", "aSb", "m"), ("m", E, "S", E, "m"), ("m", "a", "a", E, "m"), ("m", "b", "b", E, "m")]


def run(rules, state, stack, w, final):
    """First accepting run, by search; stacks longer than the word plus 2 are cut off."""
    todo = [[(state, stack, 0, "start")]]
    while todo:
        path = todo.pop(0)
        q, st, i, _ = path[-1]
        if i == len(w) and st == "" and q == final:
            return path
        for (a, c, x, y, b) in rules:
            if a == q and w.startswith(c, i) and st.startswith(x) and len(y + st) <= len(w) + 2:
                todo.append(path + [(b, y + st[len(x):], i + len(c), (c, x, y))])


W = "aabb"
d = Diagram(780, 560)
d.text(20, 18, "(a) a machine for equal blocks", size=15, bold=True, anchor="start")
xs = {"s": 90, "p": 270, "q": 450, "f": 630}
for q, x in xs.items():
    d.node(x, 108, q, r=20, double=q in "f", fill=PALE["blue"] if q in "pq" else "#ffffff", bold=True)
d.line([(40, 108), (69, 108)], arrow=True)
show = lambda s: s or "ε"
for a, c, x, y, b in COUNT:
    lab = f"{show(c)}, {show(x)} → {show(y)}"
    if a == b:
        d.loop(xs[a], 108, lab, r=20)
    else:
        d.edge((xs[a], 108), (xs[b], 108), lab, r=20, arrow=True)


def picture(path, y0, W=W):
    n = len(path)
    w = 740 / n
    base = y0 + 118
    for k, (q, st, i, _) in enumerate(path):
        x = 20 + w * (k + .5)
        d.text(x, y0 + 2, f"state {q}", size=13)
        for h, c in enumerate(reversed(st)):
            d.box(x - 16, base - 22 * (h + 1), 32, 22, c, size=14, mono=True,
                  fill=PALE["ochre"] if c.isupper() else PALE["green"])
        d.line([(x - 24, base), (x + 24, base)], lw=2.5)
        d.text(x, base + 16, "read: " + (W[:i] or "ε"), size=13)


pa = run(COUNT, "s", "", W, "f")
picture(pa, 172)
d.text(20, 344, "(b) the machine made from the grammar S → aSb | ε", size=15, bold=True, anchor="start")
pb = run(GRAMMAR, "m", "S", W, "m")
picture(pb, 380)
d.text(390, 540, "In each picture the top of the stack is the uppermost cell; a thick line is the bottom.", size=13, color=GREY)
d.save(__file__)
print(pa, pb, sep="\n")
