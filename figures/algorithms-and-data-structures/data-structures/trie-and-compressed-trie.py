"""The trie of car, card, care, cat, do, dog, and its compressed form.
Used by algorithms-and-data-structures/data-structures/tries."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, PALE

WORDS = ["car", "card", "care", "cat", "do", "dog"]
prefixes = sorted({w[:i] for w in WORDS for i in range(len(w) + 1)})
letters = {p: sorted(q for q in prefixes if len(q) == len(p) + 1 and q.startswith(p)) for p in prefixes}
keep = [p for p in prefixes if p == "" or p in WORDS or len(letters[p]) > 1]
short = {p: [q for q in keep if q != p and q.startswith(p)
             and not any(r not in (p, q) and r.startswith(p) and q.startswith(r) for r in keep)] for p in keep}


def draw(d, kids, x0, dx, dy):
    x, leaf = {}, [0]

    def place(p):
        if not kids[p]:
            x[p] = x0 + leaf[0] * dx
            leaf[0] += 1
        else:
            for q in kids[p]:
                place(q)
            x[p] = sum(x[q] for q in kids[p]) / len(kids[p])
    place("")

    def go(p, depth):
        y = 62 + depth * dy
        for q in kids[p]:
            left = x[q] <= x[p]
            d.edge((x[p], y), (x[q], y + dy), r=13)
            mx, my = (x[p] + x[q]) / 2, y + dy / 2
            d.text(mx + (-9 if left else 9), my - 4, q[len(p):], size=15, color=RED, bold=True,
                   anchor="end" if left else "start")
            go(q, depth + 1)
        d.node(x[p], y, r=13, double=p in WORDS, fill=PALE["blue"] if p in WORDS else "#ffffff")
        if p in WORDS:
            end = not kids[p]
            d.text(x[p] + (0 if end else 20), y + (27 if end else 0), p, size=13,
                   anchor="middle" if end else "start")
    go("", 0)


d = Diagram(720, 370)
d.text(15, 20, f"(a) Trie, {len(prefixes)} nodes", size=15, anchor="start", bold=True)
d.text(385, 20, f"(b) Compressed trie, {len(keep)} nodes", size=15, anchor="start", bold=True)
draw(d, letters, 40, 80, 66)
draw(d, short, 415, 80, 82)
d.save(__file__)
