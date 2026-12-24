"""What four programs manipulate while finding Ada's descendants: loop state, objects, values, facts.
The states are computed here. Used by the page Programming paradigms."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, GREEN, GREY, PALE

children = {"ada": ["bruno", "carla"], "bruno": [], "carla": ["dario"], "dario": ["elsa"], "elsa": []}
d = Diagram(820, 590)
for x, y, t in ((10, 10, "Imperative: lists that change"), (415, 10, "Object-oriented: objects and requests"),
                (10, 300, "Functional: calls and their values"), (415, 300, "Logic: facts deduced")):
    d.box(x, y, 395, 280, stroke=GREY, lw=1)
    d.text(x + 14, y + 20, t, size=15, bold=True, anchor="start")

# imperative
found, todo = [], ["ada"]
trace = [("start", list(todo), list(found))]
while todo:
    cur = todo.pop()
    for c in children[cur]:
        found.append(c)
        todo.append(c)
    trace.append((cur, list(todo), list(found)))
for x, s in ((24, "visited"), (90, "to_visit"), (205, "found")):
    d.text(x, 58, s, size=13, italic=True, anchor="start")
for i, (c, t, f) in enumerate(trace):
    y = 84 + i * 32
    d.box(20, y - 14, 375, 28, fill=PALE["blue"] if i % 2 else "#ffffff", stroke=GREY, lw=.8)
    d.text(24, y, c, size=13, anchor="start")
    d.text(90, y, ", ".join(t) or "(empty)", size=13, anchor="start")
    d.text(205, y, ", ".join(f) or "(empty)", size=13, anchor="start")


def desc(p):
    return [n for c in children[p] for n in [c] + desc(c)]


# the tree, drawn once as objects and once as calls
P = {"ada": (150, 70), "bruno": (65, 130), "carla": (235, 130), "dario": (235, 190), "elsa": (235, 250)}
for p, (x, y) in P.items():
    for c in children[p]:
        cx, cy = P[c]
        d.line([(415 + x + (cx - x) * .25, y + 13), (415 + cx, cy - 15)], arrow=True, color=BLUE)
        d.line([(10 + cx, 290 + cy - 15), (10 + x + (cx - x) * .25, 290 + y + 13)], arrow=True, color=GREEN)
    d.box(415 + x - 48, y - 14, 96, 28, p, fill=PALE["ochre"], r=10, size=13)
    d.box(10 + x - 48, 290 + y - 14, 96, 28, f"d({p})", fill=PALE["green"], size=13)
    if p != "ada":
        side = 54
        d.text(10 + x + (side if p != "bruno" else 0), 290 + y + (0 if p != "bruno" else 24),
               "[" + ", ".join(desc(p)) + "]", size=13, anchor="start" if p != "bruno" else "middle")
d.text(10 + 205, 360, "[" + ", ".join(desc("ada")) + "]", size=13, anchor="start")
d.text(429, 200, "arrow: “who are", size=13, color=BLUE, anchor="start")
d.text(429, 218, "your descendants?”", size=13, color=BLUE, anchor="start")
d.text(24, 490, "arrow: value", size=13, color=GREEN, anchor="start")
d.text(24, 508, "returned", size=13, color=GREEN, anchor="start")

# logic
parent = [(p, c) for p in children for c in children[p]]
known, rounds = set(parent), [parent]
while True:
    new = sorted({(x, y) for x, z in parent for w, y in known if z == w} - known)
    if not new:
        break
    known |= set(new)
    rounds.append(new)
y = 350
for i, r in enumerate(rounds):
    d.text(429, y, "from the first rule" if i == 0 else f"second rule, round {i}", size=13, italic=True, anchor="start")
    y += 24
    for k in range(0, len(r), 2):
        for j, (a, b) in enumerate(r[k:k + 2]):
            d.box(429 + j * 184, y - 12, 176, 26, f"ancestor({a}, {b})", fill=PALE["red"] if i else "#ffffff", size=13)
        y += 32
    y += 8
d.save(__file__)
