import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

g = np.linspace(-1.2, 2.2, 86)
X, Y = np.meshgrid(g, g)
F = X**3 + Y**3 - 3 * X * Y
fig, ax = plt.subplots(figsize=(5, 4.8))
for lev, col in ((-0.5, BLUE), (0, RED), (1, OCHRE), (3, GREEN)):
    c = ax.contour(X, Y, F, levels=[lev], colors=col, linestyles="-", linewidths=1.8)
    ax.clabel(c, fmt=lambda v: f"{v:g}".replace("-", "\u2212"), fontsize=10)
ax.plot([0, 1], [0, 1], "o", color=INK)
ax.text(1.0, 0.94, "min", ha="center", va="top")
ax.text(0.1, -0.1, "saddle", ha="left", va="top")
ax.set(xlabel="$x$", ylabel="$y$", aspect="equal", xlim=(-1.2, 2.2), ylim=(-1.2, 2.2))
save(fig)
