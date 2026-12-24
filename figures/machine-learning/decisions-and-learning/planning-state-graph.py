"""State graph of the one-van, one-parcel delivery problem with the shortest plan highlighted.
Used by machine-learning/decisions-and-learning/automated-planning."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
from collections import deque

def moves(s):
    van, parcel = s
    other = "B" if van == "A" else "A"
    yield f"drive({van},{other})", (other, parcel)
    if parcel == van:
        yield f"load({van})", (van, "van")
    if parcel == "van":
        yield f"unload({van})", (van, van)

start = ("A", "B")
dist, prev, q = {start: 0}, {}, deque([start])
while q:
    s = q.popleft()
    for name, t in moves(s):
        if t not in dist:
            dist[t] = dist[s] + 1; prev[t] = s; q.append(t)
goal = next(s for s in dist if s[1] == "A")
path = {goal}
s, steps = goal, set()
while s in prev:
    steps.add((prev[s], s)); s = prev[s]; path.add(s)
print(dist)
X = {"B": 110, "van": 350, "A": 590}
Y = {"A": 80, "B": 230}
d = Diagram(700, 300)
W, H = 124, 52
for s in dist:
    x, y = X[s[1]], Y[s[0]]
    d.box(x - W / 2, y - H / 2, W, H, f"van at {s[0]}\nparcel " + ("in van" if s[1] == "van" else f"at {s[1]}"),
          fill=PALE["green"] if s[1] == "A" else PALE["blue"] if s in path else "#ffffff", size=13)
    for name, t in moves(s):
        x2, y2 = X[t[1]], Y[t[0]]
        on = (s, t) in steps
        c, lw = (RED, 3) if on else (GREY, 1.5)
        if x == x2:
            sg = 1 if y2 > y else -1
            ox = -14 * sg
            d.line([(x + ox, y + sg * H / 2), (x + ox, y2 - sg * H / 2)], color=c, lw=lw, arrow=True)
            d.text(x + ox + (-6 if ox < 0 else 6), 155 - 12 * sg, name, size=12, color=c, anchor="end" if ox < 0 else "start")
        else:
            sg = 1 if x2 > x else -1
            oy = -10 * sg
            d.line([(x + sg * W / 2, y + oy), (x2 - sg * W / 2, y + oy)], color=c, lw=lw, arrow=True)
            d.text((x + x2) / 2, y + oy - 11 * sg, name, size=12, color=c)
d.text(110, 30, "start", bold=True); d.text(590, 30, "goal states", bold=True)
d.save(__file__)
