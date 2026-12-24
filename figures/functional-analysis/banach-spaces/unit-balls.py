import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

t = np.linspace(0, 2 * np.pi, 121)
fig, ax = plt.subplots(figsize=(4.4, 4.2))
ax.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], color=GREEN)
ax.plot(np.cos(t), np.sin(t), color=BLUE)
ax.plot([1, 0, -1, 0, 1], [0, 1, 0, -1, 0], color=RED)
for r in [((-1.35, 0), (2.7, 0)), ((0, -1.35), (0, 2.7))]:
    arrow(ax, *r, lw=1)
ax.text(0.2, 0.42, r"$\|x\|_1$", color=RED)
ax.plot([-0.707, -1.12], [0.707, 1.12], color=BLUE, lw=0.8)
ax.text(-1.14, 1.12, r"$\|x\|_2$", color=BLUE, ha="right", va="bottom")
ax.text(1.06, 0.8, r"$\|x\|_\infty$", color=GREEN)
ax.text(1.38, -0.05, "$x_1$")
ax.text(0.07, 1.3, "$x_2$")
ax.set_xlim(-1.5, 1.6)
ax.set_ylim(-1.45, 1.5)
bare(ax)
save(fig)
