"""Ten simulated species that all die out at the same instant, sampled as fossils at different rates.

The last finds are smeared over millions of years before the true extinction (Signor-Lipps effect).
Used by content/evolutionary-biology/history-of-life/fossils-and-taphonomy.md
"""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

RATES = [6, 4, 3, 2, 1.2, 0.8, 0.5, 0.4, 0.3, 0.2]  # finds per Myr
SPAN = 10  # Myr of rock before the extinction
random.seed(11801)  # one run, chosen because its gaps lie close to their mean values 1/rate

fig = Svg(660, 400)
x = lambda before: 590 - before * 44  # before: Myr before the extinction
fig.text(12, 24, "finds per Myr", 13, anchor="start")
fig.text(584, 24, "all ten species die out here", 13, RED, "end")
fig.line(x(0), 32, x(0), 352, RED, 2)
for i, r in enumerate(RATES):
    y = 50 + 31 * i
    finds, t = [], SPAN
    while True:  # Poisson process: exponential waiting times
        t -= random.expovariate(r)
        if t < 0:
            break
        finds.append(t)
    fig.text(100, y + 5, f"{r:g}", 13, anchor="end")
    fig.line(x(finds[0]), y, x(finds[-1]), y, BLUE, 2)
    fig.line(x(finds[-1]) + 6, y, x(0) - 3, y, INK, 1.2, "3 4")
    ticks = "".join(f"M{x(f):.1f},{y - 4}v8" for f in finds[:-1])
    fig.raw(f'<path d="{ticks}" stroke="{BLUE}" stroke-width="1"/>')
    fig.circle(x(finds[-1]), y, 4.5, fill=BLUE, stroke=BLUE)
    fig.text(604, y + 5, f"{finds[-1]:.1f}", 13, anchor="start")
    print(r, len(finds), round(finds[-1], 2), "expected gap", round(1 / r, 2))
fig.text(652, 24, "gap", 13, anchor="end")
fig.line(x(SPAN), 352, x(0), 352, INK, 1.4)
for b in range(0, SPAN + 1, 2):
    fig.line(x(b), 352, x(b), 358, INK, 1.4)
    fig.text(x(b), 373, str(b), 13)
fig.text(370, 393, "time before the extinction (Myr)", 13)
fig.save(__file__)
