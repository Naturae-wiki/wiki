import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.4, 5.2))
sq = np.array([(0, 0), (2, 1), (1, 3), (-1, 2)])
ax.fill(sq[:, 0], sq[:, 1], color=OCHRE, alpha=0.25, lw=0)
for t in (0, 1):
    p = np.array((0, 0)) + t * np.array((-1, 2))
    ax.plot([p[0], p[0] + 2], [p[1], p[1] + 1], color=OCHRE, lw=1.3)
    q = t * np.array((2, 1))
    ax.plot([q[0], q[0] - 1], [q[1], q[1] + 2], color=OCHRE, lw=1.3)
for a in range(-4, 5):
    for b in range(-3, 4):
        c = (a + 3 * b) % 5
        ax.plot([a], [b], "o", color=RED if c == 0 else BLUE, ms=8 if c == 0 else 4, zorder=3)
        ax.text(a + 0.13, b - 0.13, str(c), fontsize=9, ha="left", va="top", color=RED if c == 0 else INK, zorder=4)
for x, y, s, dx, dy in ((0, 0, "$0$", -0.17, -0.1), (2, 1, "$2+i$", 0.14, 0.1), (-1, 2, "$-1+2i$", -0.1, 0.12)):
    ax.text(x + dx, y + dy, s, ha="left" if dx > 0 else "right", va="bottom" if dy > 0 else "top", fontsize=11, color=RED)
bare(ax)
save(fig)
