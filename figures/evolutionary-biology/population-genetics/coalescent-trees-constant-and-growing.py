"""Two genealogies of six gene copies: expected coalescence times in a population of constant size,
and the same times transformed for exponential growth, t = ln(1 + g*tau)/g with g = 20.
Time in units of 2N generations (N = present size); each tree is scaled to its own height.
Used by content/evolutionary-biology/population-genetics/coalescent-theory.md
"""
import sys
from math import log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

n, g = 6, 20
tau, s = [], 0
for k in range(n, 1, -1):
    s += 2 / (k * (k - 1))
    tau.append(s)
grown = [log(1 + g * t) / g for t in tau]
MERGE = [(0, 1), (3, 4), (0, 2), (3, 5), (0, 3)]  # leaves standing for the two merging lineages

fig = Svg(660, 390)
for x0, times, col, title, ticks in (
        (75, tau, BLUE, "Constant size", (0, 0.5, 1, 1.5)),
        (405, grown, RED, "Exponential growth", (0, 0.05, 0.1, 0.15))):
    y = lambda t: 330 - 265 * t / times[-1]
    fig.text(x0 + 105, 24, title, 15, weight="bold")
    fig.line(x0 - 18, 330, x0 - 18, 55, INK, 1.2)
    for t in ticks:
        fig.line(x0 - 24, y(t), x0 - 18, y(t), INK, 1.2)
        fig.text(x0 - 28, y(t) + 5, f"{t:g}", 13, anchor="end")
    pos = {i: (x0 + 10 + 34 * i, 0.0) for i in range(n)}
    for (a, b), t, k in zip(MERGE, times, range(n, 1, -1)):
        (xa, ta), (xb, tb) = pos[a], pos[b]
        fig.path([(xa, y(ta)), (xa, y(t)), (xb, y(t)), (xb, y(tb))], col, 2.2)
        pos[a] = ((xa + xb) / 2, t)
        del pos[b]
    for i in range(n):
        fig.circle(x0 + 10 + 34 * i, 330, 4, fill=col, stroke=col)
        fig.text(x0 + 10 + 34 * i, 351, str(i + 1), 13)
    fig.circle(pos[0][0], y(times[-1]), 5, fill="#ffffff", stroke=col, width=2)
    fig.text(pos[0][0], y(times[-1]) - 12, f"common ancestor: {times[-1]:.2f}", 13)
fig.text(330, 378, "sampled copies (present); vertical axes: time before present, in units of 2N generations", 13)
fig.save(__file__)
