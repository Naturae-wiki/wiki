import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def queue(ax, x0, width, y, color, n=16):
    """n sticks of a queue of type omega, shrinking towards x0 + width."""
    r = 0.8 ** np.arange(n)
    for t in r:
        ax.plot([x0 + width * (1 - t)] * 2, [y - 0.32 * t, y + 0.32 * t], color=color, lw=1.6)


def stick(ax, x, y):
    ax.plot([x, x], [y - 0.32, y + 0.32], color=RED, lw=2.4)


fig, ax = plt.subplots(figsize=(6.6, 3.8))
queue(ax, 0, 4, 3, BLUE)
stick(ax, -0.7, 2)
queue(ax, 0, 4, 2, BLUE)
queue(ax, 0, 4, 1, BLUE)
stick(ax, 4.5, 1)
queue(ax, 0, 4, 0, BLUE)
queue(ax, 4.5, 4, 0, GREEN)
for y, s in zip((3, 2, 1, 0), (r"$\omega$", r"$1+\omega=\omega$", r"$\omega+1$", r"$\omega\cdot 2$")):
    ax.text(-1.2, y, s, ha="right", va="center")
ax.set_xlim(-4.2, 8.8)
ax.set_ylim(-0.6, 3.6)
ax.axis("off")
save(fig)
