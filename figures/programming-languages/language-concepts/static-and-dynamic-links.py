"""Environments while g runs, called by f: static links lead to the global x, dynamic links to the x
of f. The answers are computed by following the links.
Used by programming-languages/language-concepts/scope-and-binding."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

ENV = {"global": {"x": 1}, "call of f": {"x": 2}, "call of g": {}}
STATIC = {"call of g": "global", "call of f": "global", "global": None}
DYNAMIC = {"call of g": "call of f", "call of f": "global", "global": None}


def find(name, links):
    here, path = "call of g", []
    while name not in ENV[here]:
        path.append((here, links[here]))
        here = links[here]
    return ENV[here][name], path


d = Diagram(780, 330)
code = ["let x = 1", "function g():", "    return x", "function f():", "    let x = 2", "    return g()", "print f()"]
d.text(16, 24, "program", size=15, bold=True, anchor="start")
d.box(16, 48, 166, 200, stroke=GREY, r=5)
for i, row in enumerate(code):
    d.text(28, 70 + i * 26, row, size=14, mono=True, anchor="start")
Y = {"global": 48, "call of f": 128, "call of g": 208}
BODY = {"global": "x = 1, g, f", "call of f": "x = 2", "call of g": "x is free here"}
for x0, links, title, col, dash in ((230, STATIC, "static links", BLUE, None), (510, DYNAMIC, "dynamic links", RED, "6 4")):
    value, path = find("x", links)
    d.text(x0 + 85, 24, title, size=15, bold=True, color=col)
    for s, y in Y.items():
        used = value == ENV[s].get("x")
        d.box(x0, y, 170, 52, f"{s}\n{BODY[s]}", size=13, fill=PALE["ochre"] if used else "#ffffff", lw=2.5 if used else 1.5)
    for a, b in links.items():
        if b is None:
            continue
        on = (a, b) in path
        out = 40 if (a, b) == ("call of g", "global") else 20
        ya, yb = Y[a] + 26, Y[b] + (16 if out == 40 else 36)
        d.line([(x0 + 170, ya), (x0 + 170 + out, ya), (x0 + 170 + out, yb), (x0 + 172, yb)], arrow=True,
               color=col if on else GREY, lw=2.5 if on else 1.2, dash=dash)
    d.text(x0 + 85, 284, f"g finds x = {value}", size=15, bold=True, color=col)
d.text(390, 316, "Thick links are followed in the search for x; the shaded box is where the search ends.", size=13)
d.save(__file__)
