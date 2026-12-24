import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

n = 12
fig, ax = plt.subplots(figsize=(5.6, 5.6))
for a in range(1, n):
    ax.text(a, 0.15, str(a), ha="center", va="center", fontsize=10, weight="bold")
    ax.text(0.15, a, str(a), ha="center", va="center", fontsize=10, weight="bold")
    for b in range(1, n):
        p = a * b % n
        if p in (0, 1):
            ax.add_patch(plt.Rectangle((b - 0.47, a - 0.47), 0.94, 0.94, color=RED if p == 0 else BLUE, lw=0))
        ax.text(b, a, str(p), ha="center", va="center", fontsize=9,
                color="white" if p in (0, 1) else INK, alpha=1 if p in (0, 1) else 0.6)
ax.plot([0.45, n - 0.4], [0.45, 0.45], color=INK, lw=1)
ax.plot([0.45, 0.45], [0.45, n - 0.4], color=INK, lw=1)
ax.set_xlim(-0.2, n - 0.3)
ax.set_ylim(n - 0.3, -0.2)
bare(ax)
save(fig)
