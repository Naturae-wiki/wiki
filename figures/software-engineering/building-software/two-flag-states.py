"""Reachable state graphs of two flag-based locks for two processes, found by search.
Used by software-engineering/building-software/model-checking."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, OCHRE, GREY, PALE


def check_then_set(m, o):
    return (1 if o != 2 else None) if m == 0 else (m + 1) % 3


def set_then_check(m, o):
    return (2 if o == 0 else None) if m == 1 else (m + 1) % 3


def search(rule):
    parent, queue, edges = {(0, 0): None}, [(0, 0)], []
    for s in queue:
        for t in ((rule(*s), s[1]), (s[0], rule(s[1], s[0]))):
            if None in t:
                continue
            edges.append((s, t))
            if t not in parent:
                parent[t] = s
                queue.append(t)
    return parent, edges


d = Diagram(760, 430)
for x0, title, rule in ((70, "Check, then set the flag", check_then_set), (450, "Set the flag, then check", set_then_check)):
    parent, edges = search(rule)
    P = lambda s: (x0 + 120 * s[0], 90 + 120 * s[1])
    d.text(x0 + 120, 24, title, bold=True, size=15)
    path, s = set(), (2, 2)
    while parent.get(s):
        path.add((parent[s], s))
        s = parent[s]
    for s, t in edges:
        hot = (s, t) in path
        back = abs(s[0] - t[0]) + abs(s[1] - t[1]) == 2  # from position 2 to 0: curve around the middle
        bend = (30 if s[0] != t[0] else -30) if back else 0
        d.edge(P(s), P(t), r=22, arrow=True, bend=bend, color=RED if hot else INK, lw=3.5 if hot else 1.3)
    out = {s for s, _ in edges}
    for a in range(3):
        for b in range(3):
            s, (x, y) = (a, b), P((a, b))
            if s not in parent:
                d.node(x, y, f"{a},{b}", r=22, stroke=GREY, color=GREY)
                d.text(x, y + 38, "not reachable", size=13)
            elif s == (2, 2):
                d.node(x, y, f"{a},{b}", r=22, fill=PALE["red"], stroke=RED, lw=3, bold=True)
                d.text(x, y + 38, "both inside", size=13, color=RED, bold=True)
            elif s not in out:
                d.node(x, y, f"{a},{b}", r=22, fill=PALE["ochre"], stroke=OCHRE, lw=3, bold=True)
                d.text(x - 13, y - 31, "deadlock", size=13, anchor="end", bold=True)
            else:
                d.node(x, y, f"{a},{b}", r=22, fill=PALE["blue"] if s == (0, 0) else "#ffffff")
d.text(380, 408, "right: process 0 moves;  down: process 1 moves;  curved: a process leaves (2 to 0)", size=13)
d.save(__file__)
