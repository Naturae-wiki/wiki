import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

b1, b2 = np.array([2.0, 1.0]), np.array([1.0, 1.0])
v = 2 * b1 + b2
fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.9))
for ax in axes:
    ax.set_xlim(-0.6, 6.4)
    ax.set_ylim(-0.6, 4.6)
    bare(ax)

ax = axes[0]
for i in range(7):
    ax.plot([i, i], [-0.6, 4.6], color="#bbb5ac", lw=0.8)
for j in range(5):
    ax.plot([-0.6, 6.4], [j, j], color="#bbb5ac", lw=0.8)
ax.plot([0, 5, 5], [0, 0, 3], color=OCHRE, lw=2, ls="--")
arrow(ax, (0, 0), (1, 0), GREEN)
arrow(ax, (0, 0), (0, 1), GREEN)
ax.text(2.7, 0.15, "5 steps", color=OCHRE)
ax.text(5.1, 1.3, "3 steps", color=OCHRE)

ax = axes[1]
for k in range(-8, 9):
    for start, d in ((k * b2, b1), (k * b1, b2)):
        p, q = start - 12 * d, start + 12 * d
        ax.plot([p[0], q[0]], [p[1], q[1]], color=BLUE, lw=0.7, alpha=0.45, clip_on=True)
ax.plot([0, 4, 5], [0, 2, 3], color=OCHRE, lw=2, ls="--")
arrow(ax, (0, 0), b1, BLUE)
arrow(ax, (0, 0), b2, BLUE)
box = dict(facecolor="white", edgecolor="none", pad=1.2)
ax.text(1.75, 0.35, r"$\vec b'_1$", color=BLUE, bbox=box)
ax.text(0.55, 1.25, r"$\vec b'_2$", color=BLUE, bbox=box)
ax.text(3.35, 1.1, "2 steps", color=OCHRE, bbox=box)
ax.text(4.8, 2.2, "1 step", color=OCHRE, bbox=box)
for ax in axes:
    arrow(ax, (0, 0), v, RED)
    ax.text(5.05, 3.2, r"$\vec v$", color=RED, bbox=dict(facecolor="white", edgecolor="none", pad=1))
save(fig)
