import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

e = [4, 3, 1, 1]
cols = [RED, BLUE, GREEN, OCHRE]
fig, ax = plt.subplots(figsize=(5.6, 4))
for i, n in enumerate(e):
    ax.text(-.25, -i-.5, rf"$R/(p^{n})$" if n > 1 else r"$R/(p)$", ha="right", va="center")
    for j in range(n):
        ax.add_patch(plt.Rectangle((j, -i), 1, -1, fc=cols[j], alpha=.35, ec=INK, lw=1))
ax.text(-.25, .4, r"$j$", ha="right", va="center")
ax.text(-.25, -4.6, "dimension", ha="right", va="center")
for j in range(4):
    ax.text(j+.5, .4, str(j), ha="center", va="center")
    ax.text(j+.5, -4.6, str(sum(n > j for n in e)), ha="center", va="center", color=cols[j], fontsize=13)
ax.set_xlim(-2.2, 4.2); ax.set_ylim(-5, .8)
bare(ax)
save(fig)
