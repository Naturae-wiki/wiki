"""Start and end of each pipeline step, computed from durations and dependencies, for one
integration job and for three. Used by continuous-integration-and-delivery."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, PALE

base = {"build": (2, []), "style check": (1, ["build"]), "unit tests": (3, ["build"])}
one = {**base, "integration": (6, ["unit tests"]), "staging": (3, ["integration", "style check"])}
three = {**base, **{f"integration {i}": (2, ["unit tests"]) for i in (1, 2, 3)},
         "staging": (3, ["integration 1", "integration 2", "integration 3", "style check"])}
U, X0 = 38, 130
d = Diagram(710, 455)


def draw(y, title, steps):
    end, need = {}, {}
    for s, (t, deps) in steps.items():
        end[s] = max((end[p] for p in deps), default=0) + t
    T = max(end.values())
    latest = {}
    for s in reversed(steps):
        users = [u for u in steps if s in steps[u][1]]
        latest[s] = min((latest[u] - steps[u][0] for u in users), default=T)
    d.text(20, y, f"{title}: ends at {T} min", anchor="start", bold=True)
    y += 16
    for s, (t, _) in steps.items():
        critical = latest[s] == end[s]
        d.text(X0 - 10, y + 11, s, size=13, anchor="end")
        d.box(X0 + (end[s] - t) * U, y, t * U, 22, f"{t}", fill=PALE["blue" if critical else "grey"],
              lw=3 if critical else 1, size=13)
        y += 28
    return y


y = draw(18, "One integration job", one)
y = draw(y + 18, "Three integration jobs", three)
d.line([(X0, y + 6), (X0 + 14 * U, y + 6)])
for m in range(0, 15, 2):
    d.line([(X0 + m * U, y + 6), (X0 + m * U, y + 11)])
    d.text(X0 + m * U, y + 20, m, size=12)
d.text(X0 + 14 * U + 14, y + 20, "min", size=12, anchor="start")
d.save(__file__)
