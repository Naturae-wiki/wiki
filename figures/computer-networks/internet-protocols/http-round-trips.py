"""Schedules for fetching one HTML file and six images named in it, in units of the round-trip time, computed
for four strategies. Page computer-networks/internet-protocols/hypertext-transfer-protocol."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

IMAGES = 6


def schedule(connections, persistent, multiplex):
    """List of rows (one per connection) of (start, kind, label)."""
    rows, free = [[(0, "open", ""), (1, "html", "H")]], [2]
    if multiplex:
        rows[0].append((2, "img", "1-6"))
        return rows
    if not persistent:
        for k in range(1, IMAGES + 1):
            t = rows[0][-1][0] + 1
            rows[0] += [(t, "open", ""), (t + 1, "img", k)]
        return rows
    for _ in range(connections - 1):       # opened once the HTML has been read
        rows.append([(2, "open", "")])
        free.append(3)
    for k in range(1, IMAGES + 1):
        c = min(range(len(rows)), key=lambda i: len([1 for e in rows[i] if e[1] == "img"]) if connections > 1 else 0)
        rows[c].append((free[c], "img", k))
        free[c] += 1
    return rows


plans = [("HTTP/1.0, one at a time", (1, False, False)), ("HTTP/1.1, one connection", (1, True, False)),
         ("HTTP/1.1, six connections", (6, True, False)), ("HTTP/2, one connection", (1, True, True))]
d = Diagram(740, 400)
x0, u, y = 200, 34, 24
color = {"open": PALE["grey"], "html": PALE["blue"], "img": PALE["ochre"]}
for name, args in plans:
    rows = schedule(*args)
    h = 26 if len(rows) == 1 else 22
    d.text(12, y + h * len(rows) / 2, name, size=14, anchor="start")
    end = 0
    for r, row in enumerate(rows):
        for t, kind, label in row:
            d.box(x0 + t * u, y + r * h, u, h, label, fill=color[kind], size=12)
            end = max(end, t + 1)
    d.text(x0 + end * u + 10, y + h * len(rows) / 2, f"{end} R", bold=True, anchor="start")
    y += h * len(rows) + 22
d.line([(x0, y), (x0 + 14 * u, y)])
for t in range(0, 15, 2):
    d.line([(x0 + t * u, y), (x0 + t * u, y + 6)])
    d.text(x0 + t * u, y + 17, t, size=13)
d.text(x0 + 7 * u, y + 38, "time in round trips R", size=13)
for x, k, s in ((130, "open", "open a connection"), (320, "html", "H: HTML file"), (490, "img", "1 to 6: images")):
    d.box(x, y + 62, 22, 18, "", fill=color[k])
    d.text(x + 30, y + 71, s, size=13, anchor="start")
d.h = int(y + 92)
d.save(__file__)
