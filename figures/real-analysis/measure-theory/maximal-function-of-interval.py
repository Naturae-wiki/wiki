import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(7, 3.6))
x = np.linspace(1, 4, 100)
ax.plot([-3, 0, 0, 1, 1, 4], [0, 0, 1, 1, 0, 0], color=BLUE, lw=3, alpha=0.4)
ax.plot(x, 1 / (2 * x), color=RED)
ax.plot(1 - x, 1 / (2 * x), color=RED)
ax.plot([0, 1], [1, 1], color=RED)
ax.axhline(0.25, color=INK, lw=1, ls="--")
ax.plot([-1, 2], [0.25, 0.25], color=GREEN, lw=3)
ax.text(3.2, 0.28, "$t = 1/4$")
ax.text(1.3, 0.45, "$Mf$", color=RED)
ax.text(1.08, 0.85, "$f$", color=BLUE)
ax.set_xlim(-3, 4)
ax.set_ylim(-0.03, 1.1)
ax.set_xlabel("$x$")
fig.tight_layout()
save(fig)
