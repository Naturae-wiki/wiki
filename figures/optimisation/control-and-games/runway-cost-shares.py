import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

costs = [6, 10, 15]
n = len(costs)
colors = [BLUE, GREEN, OCHRE]
fig, ax = plt.subplots(figsize=(6.4, 3.4))
edges = [0] + costs
for i in range(n):
    total = 0
    for k in range(i + 1):
        a, b = edges[k], edges[k + 1]
        share = (b - a) / (n - k)   # users of section k: aircraft k, ..., n-1
        total += share
        ax.barh(n - 1 - i, b - a, left=a, height=0.62, color=colors[k], alpha=0.35, edgecolor=INK, lw=1)
        ax.text((a + b) / 2, n - 1 - i, f"{share:g}", ha="center", va="center")
    ax.text(15.6, n - 1 - i, f"total {total:g}", va="center", color=RED)
ax.set(xlim=(0, 18.5), ylim=(-0.6, 2.6), xticks=edges, yticks=[2, 1, 0], xlabel="cost of the runway up to this point")
ax.set_yticklabels(["aircraft 1", "aircraft 2", "aircraft 3"])
ax.grid(False)
save(fig)
