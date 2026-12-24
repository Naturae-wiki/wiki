"""Three requests with database waits, served by blocking calls and by an event loop; times are computed.
Used by operating-systems/concurrency/event-driven-programming."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

waits = [10, 4, 7]
blocking, t = [], 0
for w in waits:
    blocking.append((t, t + 1, t + 1 + w, t + 2 + w)); t += 2 + w
start = [(i, i + 1, i + 1 + w) for i, w in enumerate(waits)]
loop, t = [None] * 3, 3
for i in sorted(range(3), key=lambda i: start[i][2]):
    t = max(t, start[i][2])
    loop[i] = (*start[i], t); t += 1

d = Diagram(760, 380)
X = lambda t: 110 + t * 23
def panel(y, title, rows, resume):
    d.text(16, y, title, anchor="start", bold=True)
    for i, r in enumerate(rows):
        yy = y + 20 + i * 34
        d.text(16, yy + 12, f"request {i + 1}", anchor="start")
        a, b, c, e = resume(r)
        d.box(X(a), yy, X(b) - X(a), 24, fill=PALE["blue"])
        d.box(X(b), yy + 4, X(c) - X(b), 16, fill="none", stroke=GREY, dash="4 4")
        d.box(X(e), yy, X(e + 1) - X(e), 24, fill=PALE["blue"])
    base = y + 128
    d.line([(X(0), base), (X(28), base)])
    for k in range(0, 28, 3):
        d.line([(X(k), base), (X(k), base + 5)]); d.text(X(k), base + 16, k, size=12)
    d.text(X(28), base - 12, "ms", size=12, anchor="end")
panel(18, "Blocking calls, one thread", blocking, lambda r: (r[0], r[1], r[2], r[2]))
panel(204, "Event loop, one thread", loop, lambda r: r)
d.save(__file__)
