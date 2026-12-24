import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(8, 2.7))
boxes = [(0, r"$\Gamma$", "consistent", INK), (3, r"$\Gamma'$", "has witnesses", BLUE),
         (6, r"$\Gamma^*$", "decides all", OCHRE), (9, r"$M$", "terms as elements", GREEN)]
for x, s, t, col in boxes:
    ax.add_patch(plt.Rectangle((x - 0.6, -0.5), 1.2, 1, fill=False, ec=col, lw=2))
    ax.text(x, 0, s, ha="center", va="center", fontsize=17, color=col)
    ax.text(x, -0.85, t, ha="center", va="center", fontsize=11)
for x, s in ((0, "add constants"), (3, "add sentences"), (6, "read off")):
    arrow(ax, (x + 0.7, 0), (1.6, 0))
    ax.text(x + 1.5, 0.75, s, ha="center", va="center", fontsize=11)
ax.set_xlim(-1, 10.4)
ax.set_ylim(-1.2, 1.1)
bare(ax)
save(fig)
