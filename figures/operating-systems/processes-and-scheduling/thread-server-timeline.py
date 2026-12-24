"""Five waiting requests served on one core by 1, 2 and 5 threads: 2 ms of computing, then 8 ms of disc each.
Used by operating-systems/processes-and-scheduling/threads."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

CPU, DISC, REQUESTS = 2, 8, 5


def serve(threads):
    """(thread, start) of each request; the core does one thing at a time, the disc all at once."""
    free, core, plan = [0] * threads, 0, []
    for _ in range(REQUESTS):
        t = min(range(threads), key=lambda i: (free[i], i))
        start = max(core, free[t])
        core = start + CPU
        free[t] = core + DISC
        plan.append((t, start))
    return plan, max(free)


d = Diagram(740, 398)
X, W, H, y = 100, 11.6, 24, 38
for n in (1, 2, 5):
    plan, end = serve(n)
    d.text(X, y - 14, f"{n} thread{'s' * (n > 1)}: finished after {end} ms", size=14, bold=True, anchor="start")
    for t in range(n):
        d.text(X - 10, y + t * H + H / 2, f"thread {t + 1}", size=12, anchor="end")
    for r, (t, start) in enumerate(plan):
        d.box(X + start * W, y + t * H + 2, CPU * W, H - 4, r + 1, fill=PALE["red"], size=12, bold=True)
        d.box(X + (start + CPU) * W, y + t * H + 2, DISC * W, H - 4, "disc", fill=PALE["blue"], size=12)
    y += n * H + 40
y -= 24
d.line([(X, y), (X + 50 * W, y)])
for ms in range(0, 51, 10):
    d.line([(X + ms * W, y), (X + ms * W, y + 5)])
    d.text(X + ms * W, y + 16, ms, size=12)
d.text(X + 25 * W, y + 36, "time in ms; a number marks the request being computed on the core", size=12)
d.save(__file__)
