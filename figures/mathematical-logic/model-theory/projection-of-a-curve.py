import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.4, 4.6))
for sign in (1, -1):
    x = sign * np.geomspace(0.202, 4.95, 120)
    ax.plot(-(x + 1 / x), x, color=BLUE, lw=2)
ax.axhline(0, color=INK, lw=0.8)
ax.axvline(0, color=INK, lw=0.8)
for s in (1, -1):
    ax.plot([2 * s, 5.15 * s], [0, 0], color=RED, lw=5, solid_capstyle="butt")
    ax.scatter([2 * s], [0], s=50, color=RED, zorder=4)
    ax.plot([2 * s, 2 * s], [0, -s], color=RED, lw=1, ls=":")
    ax.text(1.55 * s, 0.4 * s, f"${2 * s}$", color=RED, ha="center", va="center", fontsize=12)
roots = np.roots([1, 3, 1]).real
ax.plot([3, 3], [-4, 3], color=GREEN, lw=1.2, ls="--")
ax.scatter([3, 3], roots, s=30, color=GREEN, zorder=5)
ax.text(3, 3.3, "$b=3$", color=GREEN, ha="center", fontsize=11)
ax.plot([1, 1], [-4, 3], color=OCHRE, lw=1.2, ls="--")
ax.text(1, 3.3, "$b=1$", color=OCHRE, ha="center", fontsize=11)
ax.text(5.35, 0.35, "$b$", va="center", fontsize=13)
ax.text(0.25, 4.9, "$x$", ha="left", fontsize=13)
ax.set_xlim(-5.4, 5.7)
ax.set_ylim(-5.1, 5.5)
ax.axis("off")
save(fig)
