import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# phi(x) = 3x on Z_12: columns are the fibres (cosets of the kernel)
image = sorted({3 * x % 12 for x in range(12)})
fibres = {y: [x for x in range(12) if 3 * x % 12 == y] for y in image}
fig, ax = plt.subplots(figsize=(6, 4))
for i, (y, c) in enumerate(zip(image, [RED, BLUE, GREEN, OCHRE])):
    X = 1.6 * i
    ax.add_patch(plt.Rectangle((X - 0.5, 1.6), 1, 3, fc=c, alpha=0.12, ec="none"))
    ax.add_patch(plt.Rectangle((X - 0.5, 1.6), 1, 3, fc="none", ec=c, lw=1.4))
    for j, x in enumerate(fibres[y]):
        ax.text(X, 4.1 - j, str(x), ha="center", va="center", fontsize=14, color=INK)
    arrow(ax, (X, 1.5), (0, -0.95), color=c)
    ax.text(X, 0.2, str(y), ha="center", va="center", fontsize=14, color=c)
ax.text(0, 4.85, "kernel", ha="center", color=RED)
ax.text(-0.75, 3.1, r"$\mathbb{Z}_{12}$", ha="right", va="center")
ax.text(-0.75, 1.0, r"$x\mapsto 3x$", ha="right", va="center")
ax.text(-0.75, 0.2, "image", ha="right", va="center")
ax.set_xlim(-2.2, 5.5)
ax.set_ylim(-0.1, 5.2)
bare(ax)
save(fig)
