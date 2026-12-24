"""All reduction paths of (λx. x x)((λy. y) z), found by contracting every redex of every reachable
term; terms equal up to renaming are one box. Used by theory-of-computation/computability/lambda-calculus."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

# terms: a string is a variable, ("lam", x, body), ("app", f, a). No capture can occur in this term.
def subst(t, x, s):
    if isinstance(t, str):
        return s if t == x else t
    if t[0] == "lam":
        return t if t[1] == x else ("lam", t[1], subst(t[2], x, s))
    return ("app", subst(t[1], x, s), subst(t[2], x, s))


def steps(t):
    if isinstance(t, str):
        return []
    if t[0] == "lam":
        return [("lam", t[1], b) for b in steps(t[2])]
    out = [subst(t[1][2], t[1][1], t[2])] if t[1][0] == "lam" else []
    return out + [("app", f, t[2]) for f in steps(t[1])] + [("app", t[1], a) for a in steps(t[2])]


def show(t):
    if isinstance(t, str):
        return t
    if t[0] == "lam":
        return f"λ{t[1]}. {show(t[2])}"
    f, a = (show(s) if isinstance(s, str) else f"({show(s)})" for s in t[1:])
    return f"{f} {a}"


start = ("app", ("lam", "x", ("app", "x", "x")), ("app", ("lam", "y", "y"), "z"))
edges, todo, seen = [], [start], {start}
while todo:
    t = todo.pop(0)
    for u in steps(t):
        edges.append((show(t), show(u)))
        if u not in seen:
            seen.add(u)
            todo.append(u)
print(*edges, sep="\n")
S = show(start)
pos = {S: (370, 36), "((λy. y) z) ((λy. y) z)": (200, 130), "(λx. x x) z": (610, 175),
       "z ((λy. y) z)": (105, 225), "((λy. y) z) z": (315, 225), "z z": (370, 325)}
assert set(pos) == {show(t) for t in seen}
wd = lambda s: 30 + 7.6 * len(s)
d = Diagram(760, 360)
for s, (x, y) in pos.items():
    d.box(x - wd(s) / 2, y - 18, wd(s), 36, s, r=8, size=15,
          fill=PALE["ochre"] if s == S else PALE["green"] if s == "z z" else "#ffffff",
          lw=3 if s == "z z" else 1.5)
for a, b in dict.fromkeys(edges):
    (x0, y0), (x1, y1) = pos[a], pos[b]
    dx = x1 - x0
    lim = lambda s, v: max(-wd(s) / 2 + 14, min(wd(s) / 2 - 14, v))
    d.line([(x0 + lim(a, dx * .3), y0 + 18), (x1 - lim(b, dx * .3), y1 - 19)], arrow=True)
d.text(160, 76, "outer redex first", size=13, color=GREY)
d.text(600, 98, "inner redex first", size=13, color=GREY)
d.text(425, 325, "normal form", size=13, anchor="start")
d.save(__file__)
