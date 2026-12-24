"""The two parse trees of 2+3*4 in the grammar E -> E+E | E*E | n, found by enumeration and drawn with
the value of every subexpression. Used by theory-of-computation/automata-and-languages/context-free-grammars."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE


def trees(s):
    """All parse trees of s as nested tuples."""
    out = [("E", s)] if s.isdigit() else []
    for i, c in enumerate(s):
        if c in "+*":
            out += [("E", a, c, b) for a in trees(s[:i]) for b in trees(s[i + 1:])]
    return out


def value(t):
    if len(t) == 2:
        return int(t[1])
    return value(t[1]) + value(t[3]) if t[2] == "+" else value(t[1]) * value(t[3])


ts = trees("2+3*4")
assert len(ts) == 2
d = Diagram(720, 340)
W = 62


def draw(t, x0, depth, leaf, side=1):
    """Draw t; leaf counts the terminals placed so far. Returns the position of its root."""
    y = 66 + 62 * depth
    kids = []
    for part in t[1:]:
        if isinstance(part, tuple):
            kids.append(draw(part, x0, depth + 1, leaf, 1 if kids else -1))
        else:
            kids.append((x0 + W * leaf[0], y + 62, part))
            leaf[0] += 1
    x = (kids[0][0] + kids[-1][0]) / 2 if len(kids) != 3 else kids[1][0]
    for kx, ky, lab in kids:
        d.line([(x, y), (kx, ky)])
        if lab:
            d.box(kx - 14, ky - 14, 28, 28, lab, fill=PALE["ochre"], size=17, bold=True)
    d.node(x, y, "E", r=16, fill=PALE["blue"], bold=True)
    d.text(x + 21 * side, y - 12, f"= {value(t)}", size=13, anchor="start" if side > 0 else "end")
    return x, y, ""


for k, t in enumerate(ts):
    x0 = 60 + 370 * k
    draw(t, x0, 0, [0])
    inner = f"2 + (3 * 4) = {value(t)}" if value(t) == 14 else f"(2 + 3) * 4 = {value(t)}"
    d.text(x0 + 2 * W, 20, f"({'ab'[k]})", size=15, bold=True)
    d.text(x0 + 2 * W, 318, f"read as {inner}", size=15)
d.save(__file__)
print(ts)
