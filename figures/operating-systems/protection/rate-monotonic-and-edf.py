"""Simulated schedules of tasks (2, 4) and (3, 6) under rate-monotonic and earliest-deadline-first rules.
Used by operating-systems/protection/real-time-systems."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, PALE

C, T = [2, 3], [4, 6]
def simulate(key, end):
    left, dead, out, missed = [0, 0], [0, 0], [], None
    for t in range(end + 1):
        for i in (0, 1):
            if t % T[i] == 0:
                if left[i] and missed is None: missed = (i, t, left[i])
                left[i], dead[i] = C[i], t + T[i]
        if missed or t == end: return out, missed
        ready = [i for i in (0, 1) if left[i]]
        i = min(ready, key=lambda i: key(i, dead)) if ready else None
        if i is not None: left[i] -= 1
        out.append(i)

d = Diagram(760, 370)
X = lambda t: 90 + t * 52
for y, title, key in ((20, "Rate-monotonic: the shorter period first", lambda i, dl: T[i]),
                      (205, "Earliest deadline first", lambda i, dl: (dl[i], i))):
    run, missed = simulate(key, 12)
    d.text(16, y, title, anchor="start", bold=True)
    for i in (0, 1):
        yy = y + 24 + i * 46
        d.text(16, yy + 16, f"task {i + 1}", anchor="start")
        d.line([(X(0), yy + 30), (X(12), yy + 30)])
        t = 0
        while t < len(run):
            u = t
            while u < len(run) and run[u] == run[t]: u += 1
            if run[t] == i:
                d.box(X(t), yy + 6, X(u) - X(t), 24, fill=PALE[("blue", "ochre")[i]])
            t = u
        for t in range(0, 13, T[i]):
            d.line([(X(t), yy - 2), (X(t), yy + 30)], lw=2.5)
    for t in range(0, 13, 2):
        d.text(X(t), y + 114, t, size=12)
    if missed:
        d.text(X(missed[1]) + 12, y + 86, f"deadline missed, {missed[2]} unit left to do", anchor="start", color=RED, bold=True)
d.text(16, 352, "Thick ticks mark the release of a job, which is also the deadline of the one before.", anchor="start", size=13)
d.save(__file__)
