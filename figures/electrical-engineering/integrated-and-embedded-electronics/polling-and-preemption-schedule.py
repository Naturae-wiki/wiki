import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

# The same three tasks under a polling loop and under preemption.
fig, b = plt.subplots(figsize=(9, 3.9))
TASK = (("control", 2, RED, "//"), ("filter", 5, BLUE, ""), ("report", 10, GREEN, ""))
PRE = (([(k * 2, .5) for k in range(5)]), [(.5, 1.5), (5, 1), (6.5, .5)], [(2.5, 1.5), (4.5, .5), (7, 1)])
LOOP = ([(0, .5), (5, .5), (7, .5), (8, .5)], [(.5, 1.5), (5.5, 1.5)], [(2, 3)])
for y0, S in ((4.2, LOOP), (0, PRE)):
    for k, ((n, T, c, h), seg) in enumerate(zip(TASK, S)):
        y = y0 + 2.2 - 1.1 * k
        b.plot([0, 10], [y, y], color=INK, lw=.7); b.text(-.15, y + .3, n, ha="right", va="center", fontsize=10)
        for s, d in seg:
            b.add_patch(plt.Rectangle((s, y), d, .6, fc=c, alpha=.55, lw=0)); b.add_patch(plt.Rectangle((s, y), d, .6, fill=False, ec=INK, lw=.9, hatch=None if h == "" else h))
        for r in range(0, 10, T):
            b.plot([r, r], [y, y + .85], color=INK, lw=1.8)
b.plot(4, 6.4 + .3, "x", color=INK, ms=9, mew=2.2); b.text(4.15, 6.72, "lost", va="center", fontsize=9.5)
b.text(0, 7.5, "polling loop", fontsize=11); b.text(0, 3.3, "preemption, shortest period first", fontsize=11)
b.set(xlim=(-1.1, 10.1), ylim=(-.1, 7.9), xticks=range(0, 11, 2), yticks=[], xlabel="time (ms)")
for s in ("left", "top", "right"): b.spines[s].set_visible(False)
fig.tight_layout(); save(fig)
