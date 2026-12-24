"""Depth-first search tree for the query ancestor(ada, W) over three parent facts and two rules, built
by expanding the goals. Used by the page Logic programming."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

facts = [("ada", "bruno"), ("ada", "carla"), ("carla", "dario")]
d = Diagram(860, 470)


def leaves(kids):
    return sum(leaves(k[2]) for k in kids) or 1


def ancestor(p):
    """tree nodes are (edge label, text, children)"""
    direct = [(f"W = {c}", f"solved:\nW = {c}", []) for q, c in facts if q == p] or [("", "no fact", [])]
    via = [(f"Z = {c}", f"ancestor({c}, W)", ancestor(c)) for q, c in facts if q == p] or [("", "no fact", [])]
    if p in {q for q, _ in facts}:
        return [("rule 1", f"parent({p}, W)", direct),
                ("rule 2", f"parent({p}, Z),\nancestor(Z, W)", via)]
    return [("rules 1, 2", f"needs a child\nof {p}: no fact", [])]


W = 860 / leaves(ancestor("ada"))


def draw(label, text, kids, x0, y, parent):
    w = W * leaves(kids)
    x = x0 + w / 2
    solved, dead = text.startswith("solved"), "no fact" in text
    if parent:
        px, py = parent
        d.line([(px, py), (x, y - 21)], arrow=True, color=GREY)
        dx = x - px
        # labels sit beside vertical edges and above the outer side of slanted ones
        shift, up = (8, 0) if abs(dx) < 5 else (20 * dx / abs(dx), 10)
        d.text((px + x) / 2 + shift, (py + y - 21) / 2 - up, label, size=13, color=BLUE,
               anchor="start" if shift > 0 else "end")
    d.box(x - 72, y - 20, 144, 40, text, size=13,
          fill=PALE["green"] if solved else PALE["red"] if dead else "#ffffff", dash="5 4" if dead else None,
          r=10 if solved else 0)
    at = x0
    for k in kids:
        draw(*k, at, y + 84, (x, y + 20))
        at += W * leaves(k[2])


draw("", "ancestor(ada, W)", ancestor("ada"), 0, 26, None)
d.save(__file__)
