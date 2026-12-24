"""Gantt charts of four scheduling policies on the same four processes, computed by simulation unit by unit.
Page operating-systems/processes-and-scheduling/cpu-scheduling."""
import sys
from collections import deque
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE, GREY

JOBS = {"A": (0, 7), "B": (1, 4), "C": (2, 1), "D": (3, 3)}      # arrival, burst


def by_key(key, preempt):
    left, t, out, cur = {n: b for n, (a, b) in JOBS.items()}, 0, "", None
    while any(left.values()):
        if cur is None or preempt or not left[cur]:
            ready = [n for n in JOBS if left[n] and JOBS[n][0] <= t]
            cur = min(ready, key=lambda n: (key(n, left), n != cur, JOBS[n][0]))
        left[cur] -= 1
        out += cur
        t += 1
    return out


def round_robin(q):
    left, t, out, queue, new = {n: b for n, (a, b) in JOBS.items()}, 0, "", deque(), list(JOBS)
    while new or queue:
        while new and JOBS[new[0]][0] <= t:
            queue.append(new.pop(0))
        n = queue.popleft()
        k = min(q, left[n])
        out, t, left[n] = out + n * k, t + k, left[n] - k
        while new and JOBS[new[0]][0] <= t:
            queue.append(new.pop(0))
        if left[n]:
            queue.append(n)
    return out


ROWS = [("First come, first served", by_key(lambda n, l: JOBS[n][0], False)),
        ("Shortest job first", by_key(lambda n, l: JOBS[n][1], False)),
        ("Shortest remaining time", by_key(lambda n, l: l[n], True)),
        ("Round robin, slice 2", round_robin(2))]
FILL = dict(zip("ABCD", (PALE["ochre"], PALE["blue"], PALE["red"], PALE["green"])))
d = Diagram(760, 330)
X, U = 190, 27
d.text(X + 15 * U + 48, 24, "mean wait", size=13)
d.text(X + 15 * U + 120, 24, "response", size=13)
for i, (name, s) in enumerate(ROWS):
    y = 42 + i * 58
    d.text(X - 12, y + 16, name, size=13, anchor="end")
    t = 0
    while t < 15:
        e = t + 1
        while e < 15 and s[e] == s[t]:
            e += 1
        d.box(X + t * U, y, (e - t) * U, 32, s[t], fill=FILL[s[t]])
        t = e
    wait = sum(s.rindex(n) + 1 - a - b for n, (a, b) in JOBS.items()) / 4
    resp = sum(s.index(n) - a for n, (a, b) in JOBS.items()) / 4
    print(name, s, wait, resp)
    d.text(X + 15 * U + 48, y + 16, f"{wait:.2f}")
    d.text(X + 15 * U + 120, y + 16, f"{resp:.2f}")
yb = 42 + 3 * 58 + 44
for t in range(16):
    d.line([(X + t * U, 36), (X + t * U, yb)], color="#d8d3cb", lw=1)
    if t % 5 == 0 or t < 4:
        d.text(X + t * U, yb + 12, t, size=12)
for n, (a, b) in JOBS.items():
    d.text(X + a * U, yb + 30, n, size=13, bold=True)
d.text(X - 12, yb + 30, "arrivals", size=13, anchor="end")
d.text(X + 15 * U, yb + 30, "time (ms)", size=13)
d.save(__file__)
