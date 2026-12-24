import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(7.5, 1.9))
h = np.sqrt(3) / 2
tris = set()
for i in range(7):
    ax.fill([i, i + 1, i + 0.5], [0, 0, h], color=BLUE, alpha=0.18, lw=0)
    tris.add(frozenset((i % 7, (i + 1) % 7, (i + 3) % 7)))
    tris.add(frozenset(((i + 1) % 7, (i + 3) % 7, (i + 4) % 7)))
    ax.plot([i + 1, i + 0.5], [0, h], color=INK, lw=1)
    if i:
        ax.plot([i, i + 0.5], [0, h], color=INK, lw=1)
assert len(tris) == 14
ax.plot([0, 7], [0, 0], color=RED, lw=2.2)
ax.plot([0.5, 7.5], [h, h], color=RED, lw=2.2)
for x in (0, 7):
    ax.plot([x, x + 0.5], [0, h], color=GREEN, lw=2.2)
for i in range(8):
    ax.plot([i, i + 0.5], [0, h], "o", color=INK, ms=4)
    ax.text(i, -0.12, f"${i % 7}$", ha="center", va="top")
    ax.text(i + 0.5, h + 0.1, f"${(i + 3) % 7}$", ha="center", va="bottom")
ax.set_xlim(-0.3, 7.8)
ax.set_ylim(-0.45, h + 0.45)
bare(ax)
save(fig)
