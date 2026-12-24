import sys
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

classes = [12, 12, 15, 20]
sums = sorted({1 + sum(c) for k in range(5) for c in combinations(classes, k)})
divisors = [d for d in range(1, 61) if 60 % d == 0]
common = set(sums) & set(divisors)

fig, ax = plt.subplots(figsize=(8.4, 2.4))
for y, values, color in ((1, sums, BLUE), (0, divisors, OCHRE)):
    ax.plot([0, 61], [y, y], color=INK, lw=0.6, alpha=0.4, zorder=1)
    for v in values:
        c = RED if v in common else color
        ax.plot([v], [y], "o", color=c, ms=5, zorder=3)
        ax.text(v, y + (0.17 if y else -0.17), str(v), ha="center", va="bottom" if y else "top", fontsize=8, color=c)
for v in common:
    ax.plot([v, v], [0, 1], color=RED, lw=1.2, ls="--", zorder=2)
ax.text(-2, 1, "sums of\nclass sizes", ha="right", va="center", color=BLUE, fontsize=10)
ax.text(-2, 0, "divisors\nof 60", ha="right", va="center", color=OCHRE, fontsize=10)
ax.set_xlim(-12, 63)
ax.set_ylim(-0.5, 1.5)
ax.axis("off")
save(fig)
