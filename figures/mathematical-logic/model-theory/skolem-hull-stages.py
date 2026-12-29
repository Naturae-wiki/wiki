import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(8, 3.4))
stage = {0.0, 1.0}
for j in range(6):
    old = np.array(sorted(stage))
    new = {(u + v) / 2 for u in stage for v in stage} - stage
    ax.plot([0, 1], [-j, -j], color=INK, lw=0.5, alpha=0.4)
    if j:
        prev = np.array(sorted(before))
        added = np.array(sorted(stage - before))
        ax.scatter(prev, 0 * prev - j, s=16, color=INK, zorder=2)
        ax.scatter(added, 0 * added - j, s=20, color=RED, zorder=3)
    else:
        ax.scatter(old, 0 * old, s=20, color=RED, zorder=3)
    ax.text(-0.04, -j, f"$A_{j}$", ha="right", va="center", fontsize=12)
    ax.text(1.04, -j, f"{len(stage)} points", ha="left", va="center", fontsize=11)
    before, stage = set(stage), stage | new
ax.text(0, 0.35, "$0$", ha="center", fontsize=11)
ax.text(1, 0.35, "$1$", ha="center", fontsize=11)
ax.set_xlim(-0.12, 1.2)
ax.set_ylim(-5.4, 0.8)
ax.axis("off")
save(fig)
