"""Seven-state landscape and the exact probability of the global optimum under three temperature
schedules. Used by algorithms-and-data-structures/design-techniques/local-search-and-simulated-annealing."""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, PALE

E = [4, 2, 5, 6, 3, 1, 4]


def curve(sched):
    p, out = [1.0] + [0.0] * 6, [0.0]
    for T in sched:
        q = [0.0] * 7
        for i in range(7):
            for j in (i - 1, i + 1):
                m = 0.5 * min(1, exp(-(E[j] - E[i]) / T)) if 0 <= j < 7 else 0
                if m:
                    q[j] += p[i] * m
                q[i] += p[i] * (0.5 - m)
        p = q
        out.append(p[5])
    return out


d = Diagram(760, 320)
d.text(170, 20, "Cost of each state", bold=True)
for i, e in enumerate(E):
    x, h = 40 + i * 40, e * 32
    d.box(x, 250 - h, 32, h, fill={1: PALE["ochre"], 5: PALE["green"]}.get(i, PALE["grey"]))
    d.text(x + 16, 240 - h, e, size=13)
    d.text(x + 16, 264, i, size=13)
d.text(96, 284, "local", size=13)
d.text(256, 284, "global", size=13)
d.text(560, 20, "Probability of state 5", bold=True)
at = d.axes(410, 250, 260, 200, [(k / 4, k * 100) for k in range(5)], [(k / 4, k / 4) for k in range(5)], "", "")
d.text(540, 284, "step", size=13)
for name, col, dash, s in [("hot", RED, "6 4", [4] * 400), ("cold", BLUE, "2 3", [0.3] * 400),
                           ("cooling", GREEN, None, [4 * 0.99 ** k for k in range(400)])]:
    c = curve(s)
    d.line([at(k / 400, c[k]) for k in range(0, 401, 5)], color=col, dash=dash, lw=2)
    d.text(676, at(1, c[-1])[1] - (4 if name == "cold" else 0), name, size=13, color=col, anchor="start")
d.save(__file__)
