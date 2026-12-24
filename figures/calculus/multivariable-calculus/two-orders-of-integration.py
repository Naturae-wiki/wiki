import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.8))
x = np.linspace(0, 1, 60)
for ax in axs:
    ax.fill_between(x, x**2, x, color=BLUE, alpha=0.15, lw=0)
    ax.plot(x, x, color=BLUE)
    ax.plot(x, x**2, color=BLUE)
    ax.set_xlim(0, 1.08)
    ax.set_ylim(0, 1.08)
    ax.set_aspect("equal")
    ax.set_xlabel("$x$")
    ax.set_ylabel("$y$")
    ax.set_xticks([0, 1])
    ax.set_yticks([0, 1])
for c in np.arange(0.1, 0.95, 0.1):
    axs[0].plot([c, c], [c**2, c], color=RED, lw=1)
    axs[1].plot([c, np.sqrt(c)], [c, c], color=GREEN, lw=1)
axs[0].text(0.26, 0.55, "$y = x$", ha="center")
axs[0].text(0.72, 0.28, "$y = x^2$")
axs[1].text(0.26, 0.55, "$x = y$", ha="center")
axs[1].text(0.70, 0.28, r"$x = \sqrt{y}$")
fig.tight_layout()
save(fig)
