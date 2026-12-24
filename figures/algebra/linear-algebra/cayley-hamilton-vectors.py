import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A = np.array([[1.0, -1.0], [1.0, 1.0]])
v = np.array([1.0, 0.0])
a, b = A @ v, A @ A @ v
fig, ax = plt.subplots(figsize=(5.6, 4.6))
ax.plot([-0.5, 2.5], [0, 0], color="#bbb5ac", lw=0.8)
ax.plot([0, 0], [-0.3, 2.4], color="#bbb5ac", lw=0.8)
arrow(ax, a, a, BLUE, lw=1.6, ls="--")
arrow(ax, 2 * a, -2 * v, GREEN, lw=1.6, ls="--")
arrow(ax, (0, 0), v, GREEN)
arrow(ax, (0, 0), a, BLUE)
arrow(ax, (0, 0), b, RED)
ax.text(0.95, -0.2, r"$\vec v$", color=GREEN)
ax.text(1.08, 0.88, r"$A\vec v$", color=BLUE)
ax.text(2.05, 1.85, r"$2A\vec v$", color=BLUE)
ax.text(0.9, 2.08, r"$-2\vec v$", color=GREEN)
ax.text(-0.42, 1.9, r"$A^2\vec v$", color=RED)
ax.set_xlim(-0.6, 2.6)
ax.set_ylim(-0.35, 2.4)
bare(ax)
save(fig)
