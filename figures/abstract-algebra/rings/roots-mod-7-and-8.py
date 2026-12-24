import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axes = plt.subplots(1, 2, figsize=(7, 3))
for ax, n in zip(axes, (7, 8)):
    x = np.arange(n)
    y = (x**2 - 1) % n
    ax.vlines(x, 0, y, color=INK, lw=0.8)
    ax.plot(x[y != 0], y[y != 0], "o", color=BLUE)
    ax.plot(x[y == 0], y[y == 0], "s", color=RED, ms=9, clip_on=False, zorder=5)
    ax.set_xticks(x)
    ax.set_yticks(range(0, 8, 2))
    ax.set_ylim(0, 7.6)
    ax.set_xlabel(f"$x$ modulo {n}")
axes[0].set_ylabel("$x^2-1$")
fig.tight_layout()
save(fig)
