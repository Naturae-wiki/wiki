import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

P = np.array([1.5, 1.5])
c = np.array([3.0, 2.0])
k = 0.36
fig, ax = plt.subplots(figsize=(5.8, 4.2))
ax.fill([-0.5, 1.5, 1.5, -0.5], [-0.5, -0.5, 1.5, 3.5], color=GREEN, alpha=0.18)
ax.plot([-0.5, 1.5], [3.5, 1.5], color=GREEN, lw=1.8)
ax.plot([1.5, 1.5], [1.5, -0.5], color=GREEN, lw=1.8)
a = np.linspace(0, 2 * np.pi, 120)
for r in (0.8, np.sqrt(2.5), 2.3):
    ax.plot(c[0] + r * np.cos(a), c[1] + r * np.sin(a), color=INK, lw=1, alpha=0.55)
arrow(ax, P, k * np.array([1, 1]), color=BLUE)
arrow(ax, P, k * np.array([2, 0]), color=BLUE)
arrow(ax, P, k * np.array([3, 1]), color=RED)
ax.plot(*P, "o", color=INK)
ax.plot(*c, "o", color=INK)
ax.text(3.08, 2.06, "$(3,2)$")
ax.text(2.62, 1.68, r"$-\nabla f$", color=RED)
ax.text(1.8, 2.0, r"$1\,\nabla g_1$", color=BLUE, ha="center")
ax.text(1.92, 1.2, r"$2\,\nabla g_2$", color=BLUE, ha="center")
ax.text(1.38, 1.18, r"$x^*$", ha="right")
ax.text(0.1, 0.5, "feasible")
ax.set_xlim(-0.5, 4.6)
ax.set_ylim(-0.4, 3.5)
bare(ax)
save(fig)
