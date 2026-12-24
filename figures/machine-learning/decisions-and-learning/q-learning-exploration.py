"""Q-learning on the run-or-repair machine, without exploration and with 10 % random actions: the estimated
action values in the worn state against the number of steps. Used in
machine-learning/decisions-and-learning/reinforcement-learning, whose program it repeats (seed 0)."""
import math
import random
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, BLUE, GREY, INK, OCHRE

actions = {"good": ["run"], "worn": ["run", "repair"]}


def step(s, a, rng):
    if s == "good":
        return 10, "worn" if rng.random() < 0.25 else "good"
    return (4, "worn") if a == "run" else (-2, "good")


def history(eps, steps, seed=0):
    rng = random.Random(seed)
    Q = {(s, a): 0.0 for s in actions for a in actions[s]}
    count, s, out = dict.fromkeys(Q, 0), "good", []
    for _ in range(steps):
        if rng.random() < eps:
            a = rng.choice(actions[s])
        else:
            a = max(actions[s], key=lambda x: Q[s, x])
        r, t = step(s, a, rng)
        count[s, a] += 1
        target = r + 0.8 * max(Q[t, b] for b in actions[t])
        Q[s, a] += (target - Q[s, a]) / count[s, a] ** 0.7
        s = t
        out.append((Q["worn", "run"], Q["worn", "repair"]))
    return out


N = 20000
marks = sorted({int(round(10 ** (k * math.log10(N) / 90))) for k in range(91)})
d = Diagram(800, 390)
for x0, eps, title in ((60, 0.0, "No exploration"), (455, 0.1, "10 % random actions")):
    d.text(x0, 22, title, size=15, bold=True, anchor="start")
    top = 36
    ax = d.axes(x0, 330, 320, 250, [(k / math.log10(N), f"{10 ** k}") for k in range(5)],
                [(v / top, v) for v in (0, 10, 20, 30)], "steps (logarithmic scale)", "estimate in the worn state")
    h = history(eps, N)
    for v in (28, 30):
        d.line([ax(0, v / top), ax(1, v / top)], color=GREY, lw=1, dash="4 4")
    for i, col, lw in ((0, OCHRE, 1.5), (1, BLUE, 3)):
        d.line([ax(math.log10(m) / math.log10(N), h[m - 1][i] / top) for m in marks], color=col, lw=lw)
    d.text(ax(0.02, 0)[0], ax(0, 32.6 / top)[1], "dashed: true values, repair 30 and run 28", size=12, anchor="start")
    if eps == 0:
        d.text(*ax(0.75, 17.6 / top), "run: stuck at 20", color=OCHRE)
        d.text(*ax(0.75, 2 / top), "repair: never tried", color=BLUE, bold=True)
    else:
        d.text(*ax(0.60, 9 / top), "run (thin)", color=OCHRE)
        d.text(*ax(0.60, 5 / top), "repair (thick)", color=BLUE, bold=True)
    print(eps, h[-1])
d.save(__file__)
