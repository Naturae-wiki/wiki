import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# each panel: rectangles (x, y, width, height) of f and g in the unit square
panels = [((0, 0, .5, 1), (.5, 0, .5, 1)),
          ((0, .5, .5, .5), (.5, 0, .5, .5)),
          ((0, .5, 1, .5), (0, 0, 1, .5)),
          ((.5, .5, .5, .5), (0, 0, .5, .5)),
          ((.5, 0, .5, 1), (0, 0, .5, 1))]
fig, ax = plt.subplots(figsize=(8, 1.7))
for i, pair in enumerate(panels):
    x0 = 1.4 * i
    for (x, y, w, h), col, name in zip(pair, (BLUE, RED), "fg"):
        ax.add_patch(plt.Rectangle((x0 + x, y), w, h, facecolor=col, alpha=.3, edgecolor=col))
        ax.text(x0 + x + w / 2, y + h / 2, f"${name}$", ha="center", va="center", fontsize=14)
    ax.add_patch(plt.Rectangle((x0, 0), 1, 1, fill=False, edgecolor=INK, lw=1.5))
    if i:
        ax.text(x0 - .2, .5, r"$\simeq$", ha="center", va="center", fontsize=15)
ax.set_xlim(-.05, 6.65)
ax.set_ylim(-.05, 1.05)
bare(ax)
save(fig)
