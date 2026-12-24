import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

pos = {1: (0, 0), 2: (-1, 1), 3: (1, 1)}
fig, axes = plt.subplots(1, 2, figsize=(7, 3.4))
for ax, top, p in ((axes[0], 6, (0, 2)), (axes[1], 4, (-1, 2))):
    P = {**pos, top: p}
    div = [(a, b) for a in P for b in P if a != b and b % a == 0]
    # keep only covering pairs (Hasse diagram)
    cover = [(a, b) for a, b in div if not any((a, c) in div and (c, b) in div for c in P)]
    for a, b in cover:
        ax.plot(*zip(P[a], P[b]), color=INK, lw=1.6, zorder=1)
    greatest = [x for x in P if all(x % y == 0 for y in P)]
    maximal = [x for x in P if not any(a == x for a, b in div)]
    for n, q in P.items():
        col = GREEN if n in greatest else RED if n in maximal else BLUE
        ax.scatter(*q, s=620, color=col, zorder=2)
        ax.text(*q, str(n), color="white", ha="center", va="center", fontsize=14, zorder=3)
    ax.text(0, -0.75, r"$\sigma$ true" if greatest else r"$\sigma$ false", ha="center", fontsize=13)
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1, 2.4)
    bare(ax)
save(fig)
