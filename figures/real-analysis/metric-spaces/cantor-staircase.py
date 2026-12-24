import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def stage(n):
    s = [(0.0, 1.0)]
    for _ in range(n):
        s = [q for l, r in s for q in ((l, l + (r - l) / 3), (r - (r - l) / 3, r))]
    return s


fig, (a, b) = plt.subplots(2, 1, figsize=(6.4, 6), sharex=True, height_ratios=[1, 2.2])
for n in range(6):
    for l, r in stage(n):
        a.fill([l, r, r, l], [-n - 0.3, -n - 0.3, -n + 0.3, -n + 0.3], color=BLUE, lw=0)
a.set_yticks([-n for n in range(6)], [f"$C_{n}$" for n in range(6)])
a.tick_params(length=0)
for s in a.spines.values():
    s.set_visible(False)
# on each interval of C_6 the function climbs by 2^-6; between them it is constant
pts = [(p, (i + j) / 64) for i, q in enumerate(stage(6)) for j, p in enumerate(q)]
b.plot(*zip(*pts), color=RED, lw=1.8)
b.set_xticks([0, 1 / 9, 2 / 9, 1 / 3, 2 / 3, 7 / 9, 8 / 9, 1],
             ["0", "1/9", "2/9", "1/3", "2/3", "7/9", "8/9", "1"])
b.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0", "1/4", "1/2", "3/4", "1"])
b.set_xlabel("$x$")
b.set_ylabel(r"$\varphi(x)$")
fig.tight_layout()
save(fig)
