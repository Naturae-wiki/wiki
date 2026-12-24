"""Two servers processing six requests under round robin and least connections; schedules are simulated.
Used by computer-networks/internet-protocols/content-delivery-and-load-balancing."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

WORK = [6, 1, 6, 1, 6, 1]


def simulate(rule):
    jobs = [[], []]  # (request, start, end) for each server
    for t, w in enumerate(WORK):
        s = t % 2 if rule == "rr" else min((0, 1), key=lambda i: sum(e > t for _, _, e in jobs[i]))
        start = max([t] + [e for _, _, e in jobs[s]])
        jobs[s].append((t, start, start + w))
    return jobs


d = Diagram(740, 340)
X, U = 70, 35
for y, rule, name in ((0, "rr", "Round robin"), (165, "lc", "Least connections")):
    jobs = simulate(rule)
    resp = {r: e - r for row in jobs for r, _, e in row}
    print(name, [resp[r] for r in range(6)], sum(resp.values()) / 6)
    d.text(X, y + 16, f"{name}: mean response {sum(resp.values()) / 6:g} s, longest {max(resp.values())} s",
           size=14, bold=True, anchor="start")
    for i, row in enumerate(jobs):
        yy = y + 34 + 42 * i
        d.text(X - 14, yy + 16, f"S{i + 1}", bold=True, anchor="end")
        for r, a, b in row:
            d.box(X + a * U, yy, (b - a) * U, 32, f"r{r + 1}", fill=PALE["blue" if WORK[r] > 1 else "ochre"])
    ax = y + 124
    d.line([(X, ax), (X + 18 * U, ax)])
    for t in range(0, 19, 2):
        d.line([(X + t * U, ax), (X + t * U, ax + 5)])
        d.text(X + t * U, ax + 15, f"{t} s" if t == 18 else t, size=12)
d.save(__file__)
