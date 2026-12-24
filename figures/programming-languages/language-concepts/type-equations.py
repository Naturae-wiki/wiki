"""Syntax tree of (fun f. fun x. f (f x)) with initial and solved types at each node, and the equations
solved by unification. Used by programming-languages/language-concepts/type-inference."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, PALE

solved = {}


def find(t):
    while isinstance(t, str) and t in solved:
        t = solved[t]
    return t


def unify(s, t):
    s, t = find(s), find(t)
    if s == t:
        return
    if isinstance(t, str):
        solved[t] = s
    elif isinstance(s, str):
        solved[s] = t
    else:
        unify(s[0], t[0])
        unify(s[1], t[1])


def show(t, deep=False):
    t = find(t) if deep else t
    if isinstance(t, str):
        return t
    left = show(t[0], deep)
    return (f"({left})" if "→" in left else left) + " → " + show(t[1], deep)


body = ("b", "d")
nodes = {"λf": (230, 40, ("a", body)), "λx": (230, 115, body), "call 2": (230, 190, "d"), "f": (120, 275, "a"),
         "call 1": (340, 275, "c"), "f ": (230, 360, "a"), "x": (450, 360, "b")}
edges = [("λf", "λx"), ("λx", "call 2"), ("call 2", "f"), ("call 2", "call 1"), ("call 1", "f "), ("call 1", "x")]
equations = [("a", ("b", "c")), ("a", ("c", "d"))]
first = {k: show(v[2]) for k, v in nodes.items()}
for s, t in equations:
    unify(s, t)

d = Diagram(800, 420)
for p, q in edges:
    d.line([nodes[p][:2], nodes[q][:2]])
for k, (x, y, t) in nodes.items():
    call = k.startswith("call")
    d.box(x - 30, y - 16, 60, 32, k.strip(), fill=PALE["blue"] if call else "#ffffff", r=8, size=14, bold=True)
    left = k in ("f", "f ")
    tx, a = (x - 38, "end") if left else (x + 38, "start")
    d.text(tx, y - 9, first[k], anchor=a, size=14, color=RED)
    d.text(tx, y + 10, show(t, True), anchor=a, size=14, color=GREEN, bold=True)
X = 545
d.text(X, 40, "at each node", bold=True, anchor="start", size=14)
d.text(X, 62, "upper line: type given at first", anchor="start", size=13, color=RED)
d.text(X, 82, "lower line, bold: after solving", anchor="start", size=13, color=GREEN, bold=True)
d.text(X, 125, "equations", bold=True, anchor="start", size=14)
for i, (s, t) in enumerate(equations):
    d.text(X, 150 + 23 * i, f"call {i + 1}:   {s} = {show(t)}", anchor="start", size=14)
d.text(X, 215, "solution", bold=True, anchor="start", size=14)
for i, v in enumerate("acd"):
    d.text(X, 240 + 23 * i, f"{v} = {show(v, True)}", anchor="start", size=14)
d.save(__file__)
