"""Space-time diagram of three processes and three messages; Lamport and vector timestamps of
the eight events are computed from the update rules.
Used by computer-networks/distributed-systems/logical-clocks."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

# event: (process, x position, event that sent the message received here, if any)
EVENTS = {"a": (0, 1, None), "b": (0, 2, None), "d": (1, 1.5, None), "g": (2, 2, None), "e": (1, 3, "b"),
          "f": (1, 4, None), "c": (0, 5, "g"), "h": (2, 5.5, "f")}   # in an order the messages allow


def stamp():
    lam, vec, last_l, last_v = {}, {}, [0] * 3, [[0] * 3 for _ in range(3)]
    for name, (p, _, src) in EVENTS.items():
        if src:
            last_l[p] = max(last_l[p], lam[src])
            last_v[p] = [max(x, y) for x, y in zip(last_v[p], vec[src])]
        last_l[p] += 1
        last_v[p] = [x + (i == p) for i, x in enumerate(last_v[p])]
        lam[name], vec[name] = last_l[p], last_v[p]
    return lam, vec


lam, vec = stamp()
d = Diagram(760, 380)
X = lambda u: 70 + 108 * u
Y = [80, 190, 300]
for p in range(3):
    d.text(40, Y[p], f"P{p + 1}", size=15, bold=True)
    d.line([(65, Y[p]), (735, Y[p])], color=GREY, arrow=True)
past = [n for n in vec if n != "f" and vec[n][EVENTS[n][0]] <= vec["f"][EVENTS[n][0]]]
for name, (p, u, src) in EVENTS.items():
    if src:
        q, v, _ = EVENTS[src]
        d.edge((X(v), Y[q]), (X(u), Y[p]), r=16, arrow=True, color=BLUE, lw=2)
    fill = PALE["ochre"] if name == "f" else PALE["blue"] if name in past else "#ffffff"
    d.node(X(u), Y[p], name, r=16, fill=fill, bold=True)
    s = -1 if p < 2 else 1
    if name == "f":
        s = 1
    dx = 20 if name == "e" else 0   # clear of the arrow from b
    off = [30, 47] if s > 0 else [47, 30]
    d.text(X(u) + dx, Y[p] + s * off[0], f"L = {lam[name]}", size=13)
    d.text(X(u) + dx, Y[p] + s * off[1], "(" + ", ".join(map(str, vec[name])) + ")", size=13, color=RED)
d.node(80, 366, "", r=8, fill=PALE["ochre"]); d.text(95, 366, "event f", size=12, anchor="start")
d.node(190, 366, "", r=8, fill=PALE["blue"]); d.text(205, 366, "happened before f", size=12, anchor="start")
d.node(360, 366, "", r=8); d.text(375, 366, "not before f", size=12, anchor="start")
d.text(735, 366, "arrows: messages", size=12, color=BLUE, anchor="end")
d.save(__file__)
