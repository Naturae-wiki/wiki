import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.6, 4.4))
ax.fill([0, 4, 3, 0], [0, 0, 1.5, 3], color=BLUE, alpha=0.13, lw=0)
ax.plot([0, 4, 3, 0, 0], [0, 0, 1.5, 3, 0], color=BLUE, lw=1.8)
# the cut 6x + 5y = 25 meets the two sides at (10/3, 1) and (20/7, 11/7)
ax.fill([10 / 3, 3, 20 / 7], [1, 1.5, 11 / 7], color=RED, alpha=0.5, lw=0)
x = np.array([2.0, 4.1])
ax.plot(x, (25 - 6 * x) / 5, color=RED, ls="--", lw=1.6)
ax.text(1.55, 2.68, "$6x+5y=25$", color=RED)
for a in range(6):
    for b in range(4):
        ok = 6 * a + 4 * b <= 24 and a + 2 * b <= 6
        ax.plot(a, b, "o", ms=5.5, color=INK if ok else "0.75", zorder=4)
ax.plot(3, 1.5, "s", color=OCHRE, ms=5, zorder=5)
ax.annotate("relaxed optimum, value 21", (3, 1.5), xytext=(12, 4), textcoords="offset points", color=OCHRE)
ax.plot(4, 0, "o", color=GREEN, ms=10, zorder=5)
ax.annotate("integer optimum, value 20", (4, 0), xytext=(12, 12), textcoords="offset points", color=GREEN)
ax.set(xlim=(-0.3, 6.6), ylim=(-0.3, 3.4), xlabel="$x$", ylabel="$y$", yticks=range(4))
save(fig)
