import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

a = [7, 6, 4, 3, 2]
s = a[-1]
b = [v + (i < s) for i, v in enumerate(a[:-1])]
assert sum(a) == sum(b)
fig, ax = plt.subplots(figsize=(6, 2.6))
for x0, rows, red in [(0, a, lambda i, j: i == len(a) - 1), (12, b, lambda i, j: i < s and j == b[i] - 1)]:
    for i, v in enumerate(rows):
        ax.text(x0 - .8, -i, f"${v}$", ha="right", va="center")
        for j in range(v):
            ax.plot(x0 + j, -i, "o", ms=9, color=RED if red(i, j) else INK)
arrow(ax, (7.4, -1.5), (2.6, 0), color=INK, lw=1.4)
arrow(ax, (10, -2.5), (-2.6, 0), color=INK, lw=1.4)
ax.text(8.7, -1.1, "A", ha="center"); ax.text(8.7, -3.2, "B", ha="center")
ax.set_xlim(-2, 20); ax.set_ylim(-4.6, .6)
bare(ax)
save(fig)
