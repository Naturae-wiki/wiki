import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.8, 3.4))
ax.plot([0, 0.1], [0, 0], color=RED, lw=4, solid_capstyle="butt")
ax.text(0.115, 0, "$W$", va="center", color=RED)
for n in range(1, 10):
    a, b = 1 / (n + 2), 1 / n
    ax.plot([a, b], [n, n], color=BLUE, lw=4, solid_capstyle="butt")
    ax.plot([1 / (n + 1)], [n], "o", color=INK, ms=5, zorder=4)
    if n == 1:
        ax.text(b + 0.015, n, "$V_1$", va="center", color=BLUE)
    else:
        ax.text(b + 0.015, n, f"$V_{n}$", va="center", color=BLUE)
ax.set_xlim(-0.01, 1.07)
ax.set_ylim(-0.8, 9.8)
ax.set_yticks([])
ax.set_xticks([0, 0.1, 1 / 3, 0.5, 1], ["0", "1/10", "1/3", "1/2", "1"])
ax.spines["left"].set_visible(False)
save(fig)
