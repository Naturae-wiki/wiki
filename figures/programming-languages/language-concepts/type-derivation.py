"""Expression tree of `if x < 3 then x + 1 else 0` with the type computed at each node.
Used by the page Type systems."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

expr = ("if", ("<", "x", 3), ("+", "x", 1), 0)
env = {"x": "int"}
RULE = {("+", "int", "int"): "int", ("<", "int", "int"): "bool", ("if", "bool", "int", "int"): "int"}


def show(e):
    if not isinstance(e, tuple):
        return str(e)
    if e[0] == "if":
        return f"if {show(e[1])} then {show(e[2])} else {show(e[3])}"
    return f"{show(e[1])} {e[0]} {show(e[2])}"


d = Diagram(700, 330)
W, H = 82, 46


def draw(e, x, y, positions):
    """Draw the subtree of e; positions gives the coordinates of the children. Returns the type."""
    kids = e[1:] if isinstance(e, tuple) else ()
    types = []
    for k, (kx, ky, sub) in zip(kids, positions):
        types.append(draw(k, kx, ky, sub))
        d.line([(kx, ky - H / 2), (x + (kx - x) * .3, y + H / 2 + 2)], arrow=True, color=GREY)
    t = RULE[(e[0], *types)] if kids else env.get(e, "int")
    w = max(W, len(show(e)) * 8.2 + 20)
    d.box(x - w / 2, y - H / 2, w, H, fill=PALE["blue"] if t == "int" else PALE["ochre"],
          lw=2.5 if t == "bool" else 1.5)
    d.text(x, y - 10, show(e), size=14, mono=True)
    d.text(x, y + 11, ": " + t, size=14, bold=True)
    return t


pos = [(150, 170, [(85, 285, []), (215, 285, [])]), (400, 170, [(335, 285, []), (465, 285, [])]), (610, 170, [])]
draw(expr, 360, 45, pos)
d.text(188, 108, "condition", size=13, color=INK, anchor="end")
d.text(400, 108, "then", size=13, color=INK, anchor="start")
d.text(556, 108, "else", size=13, color=INK, anchor="start")
d.text(560, 285, "Arrows: types", size=13, anchor="start")
d.text(560, 303, "passed upwards", size=13, anchor="start")
d.save(__file__)
