"""Average regret of greedy, epsilon-greedy, UCB and Thompson sampling on three Bernoulli arms.
Used by machine-learning/decisions-and-learning/multi-armed-bandits."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE
import math
import random

P, T, RUNS = [0.8, 0.6, 0.4], 3000, 200

def pick(rule, n, s, t, rng):
    if 0 in n:
        return n.index(0)
    if rule == "Thompson":
        score = [rng.betavariate(1 + s[i], 1 + n[i] - s[i]) for i in range(3)]
    elif rule == "UCB":
        score = [s[i] / n[i] + math.sqrt(2 * math.log(t) / n[i]) for i in range(3)]
    elif rule == "ε-greedy" and rng.random() < 0.1:
        return rng.randrange(3)
    else:
        score = [s[i] / n[i] for i in range(3)]
    return score.index(max(score))

d = Diagram(660, 370)
top = 200
at = d.axes(60, 310, 440, 260, [(k / 3, f"{k * 1000}") for k in range(4)],
            [(k / top, str(k)) for k in range(0, 201, 50)], "round t", "average regret")
for rule, col, dash in (("greedy", GREY, "7 4"), ("ε-greedy", OCHRE, "2 3"), ("UCB", BLUE, None), ("Thompson", RED, None)):
    rng, total = random.Random(1), [0.0] * (T + 1)
    for _ in range(RUNS):
        n, s, reg = [0] * 3, [0] * 3, 0.0
        for t in range(1, T + 1):
            i = pick(rule, n, s, t, rng)
            n[i] += 1
            s[i] += rng.random() < P[i]
            reg += max(P) - P[i]
            total[t] += reg / RUNS
    print(rule, round(total[T], 1), round(total[T//2],1))
    d.line([at(t / T, total[t] / top) for t in range(0, T + 1, 50)], color=col, lw=2.5, dash=dash)
    d.text(508, at(1, total[T] / top)[1] + {"UCB": -9, "ε-greedy": 9}.get(rule, 0), f"{rule} ({total[T]:.0f})", size=13, color=col, anchor="start")
d.save(__file__)
