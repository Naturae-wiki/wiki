import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4.6, 4.6))
eps, N = 0.25, 3
c = (np.arange(N) + 0.5) / N
for x in c:
    for y in c:
        ax.add_patch(plt.Circle((x, y), eps, facecolor=BLUE, alpha=0.12, edgecolor="none"))
        ax.add_patch(plt.Circle((x, y), eps, fill=False, edgecolor=BLUE, lw=1))
        ax.plot([x], [y], "o", color=BLUE, ms=3)
for k in range(1, N):
    ax.plot([k / N, k / N], [0, 1], color=INK, lw=0.7, ls=":")
    ax.plot([0, 1], [k / N, k / N], color=INK, lw=0.7, ls=":")
ax.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color=INK, lw=2)
ax.plot([c[0], 0], [c[0], 0], color=RED, lw=1.8)
ax.text(-0.02, -0.06, "0.236", color=RED, ha="right", va="center")
ax.set_xlim(-0.2, 1.12)
ax.set_ylim(-0.12, 1.12)
bare(ax)
save(fig)
