import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4.6, 4.4))
t = np.linspace(0, 2 * np.pi, 121)
ax.plot([1, 1, -1, -1, 1], [-1, 1, 1, -1, -1], color=BLUE)
ax.plot(np.cos(t), np.sin(t), color=GREEN)
ax.plot([1, 0, -1, 0, 1], [0, 1, 0, -1, 0], color=RED)
ax.plot([0], [0], "o", color=INK, ms=4)
ax.text(0.30, 0.42, r"$d_1$", color=RED, ha="center")
ax.text(0.60, 0.58, r"$d_2$", color=GREEN, ha="center")
ax.text(0.90, 0.85, r"$d_\infty$", color=BLUE, ha="center")
ax.text(0.05, -0.12, "0", color=INK)
ax.set_xlim(-1.15, 1.15)
ax.set_ylim(-1.15, 1.15)
bare(ax)
save(fig)
