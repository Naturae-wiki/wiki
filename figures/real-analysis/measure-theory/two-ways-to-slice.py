import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 2, figsize=(8, 3.8))
x = np.linspace(0, 1, 80)
for ax in axs:
    ax.fill_between(x, 0, x**2, color=BLUE, alpha=0.15, lw=0)
    ax.plot(x, x**2, color=BLUE)
    ax.plot([1, 1], [0, 1], color=BLUE)
    ax.set_xlim(0, 1.05)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
axs[0].plot([0.7, 0.7], [0, 0.49], color=RED, lw=3)
axs[0].text(0.67, 0.56, "length $x^2$", color=RED, ha="right")
axs[1].plot([0.6, 1], [0.36, 0.36], color=RED, lw=3)
axs[1].text(0.55, 0.36, r"length $1-\sqrt{y}$", color=RED, ha="right", va="center")
fig.tight_layout()
save(fig)
