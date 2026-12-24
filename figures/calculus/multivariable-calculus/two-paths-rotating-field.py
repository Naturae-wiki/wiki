import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5, 4.8))
g = np.arange(-0.2, 1.41, 0.2)
X, Y = np.meshgrid(g, g)
ax.quiver(X, Y, -Y, X, color=INK, alpha=0.45, angles="xy", scale_units="xy", scale=9, width=0.004)
t = np.linspace(0, np.pi / 2, 60)
ax.plot(np.cos(t), np.sin(t), color=RED, lw=2.2)
ax.plot([1, 0], [0, 1], color=BLUE, lw=2.2)
arrow(ax, (np.cos(0.8), np.sin(0.8)), (-0.05 * np.sin(0.8), 0.05 * np.cos(0.8)), color=RED)
arrow(ax, (0.5, 0.5), (-0.04, 0.04), color=BLUE)
ax.plot([1, 0], [0, 1], "o", color=INK, ms=5)
box = dict(facecolor="white", edgecolor="none", pad=1.5)
ax.text(0.86, 0.82, r"arc: $\pi/2$", color=RED, bbox=box)
ax.text(0.10, 0.36, "segment: $1$", color=BLUE, bbox=box)
ax.set_xlim(-0.4, 1.5)
ax.set_ylim(-0.3, 1.55)
ax.set_aspect("equal")
ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
save(fig)
