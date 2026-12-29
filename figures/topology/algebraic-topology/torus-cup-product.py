import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4, 4))
ax.add_patch(plt.Polygon([(0, 0), (1, 0), (1, 1)], fc=OCHRE, alpha=0.25, ec="none"))
ax.add_patch(plt.Polygon([(0, 0), (0, 1), (1, 1)], fc=BLUE, alpha=0.15, ec="none"))
for p, v, c in [((0, 0), (1, 0), RED), ((0, 1), (1, 0), RED), ((0, 0), (0, 1), GREEN),
                ((1, 0), (0, 1), GREEN), ((0, 0), (1, 1), INK)]:
    ax.plot([p[0], p[0] + v[0]], [p[1], p[1] + v[1]], color=c, lw=2)
    arrow(ax, p, (0.56 * v[0], 0.56 * v[1]), color=c)
for x, y, s, c in [(0.5, -0.08, "a", RED), (0.5, 1.07, "a", RED), (-0.07, 0.5, "b", GREEN),
                   (1.07, 0.5, "b", GREEN), (0.4, 0.49, "c", INK), (0.7, 0.28, "L", INK), (0.28, 0.72, "U", INK)]:
    ax.text(x, y, f"${s}$", color=c, ha="center", va="center", fontsize=15)
ax.plot([0, 1, 0, 1], [0, 0, 1, 1], "o", color=INK, ms=6)
ax.set_xlim(-0.14, 1.14)
ax.set_ylim(-0.14, 1.14)
bare(ax)
save(fig)
