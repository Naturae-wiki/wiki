import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

M = 8
gens = [(a, b) for a in range(1, M + 1) for b in range(1, M + 1)
        if a * b >= 6 and (a - 1) * b < 6 and a * (b - 1) < 6]
assert gens == [(1, 6), (2, 3), (3, 2), (6, 1)]
fig, ax = plt.subplots(figsize=(4.8, 4.6))
xs, ys = [1], [M + .5]
for (a, b), nxt in zip(gens, gens[1:] + [None]):
    xs += [a, nxt[0] if nxt else M + .5]
    ys += [b, b]
ax.fill_between(xs, ys, M + .5, color=OCHRE, alpha=.2, lw=0)
ax.plot(xs, ys, color=OCHRE, lw=1.8)
P = [(a, b) for a in range(M + 1) for b in range(M + 1)]
inn = [p for p in P if p[0] * p[1] >= 6 and p not in gens]
out = [p for p in P if p[0] * p[1] < 6]
ax.plot(*zip(*out), "o", mfc="none", mec=INK, ms=4, clip_on=False)
ax.plot(*zip(*inn), "o", color=BLUE, ms=5)
ax.plot(*zip(*gens), "s", color=RED, ms=10)
ax.set(xlim=(0, M + .5), ylim=(0, M + .5), xlabel="$a$ (exponent of $x$)", ylabel="$b$ (exponent of $y$)", aspect="equal")
save(fig)
