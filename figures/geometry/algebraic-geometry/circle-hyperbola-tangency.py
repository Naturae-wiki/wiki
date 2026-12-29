import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4.8, 4.8))
a = np.linspace(0, 2 * np.pi, 121)
ax.plot(np.sqrt(2) * np.cos(a), np.sqrt(2) * np.sin(a), color=BLUE)
x = np.geomspace(1 / 2.5, 2.5, 60)
ax.plot(x, 1 / x, color=RED)
ax.plot(-x, -1 / x, color=RED)
ax.plot([-2.3, 2.3], [-2.3, 2.3], color=INK, lw=1, ls="--")
ax.plot([1, -1], [1, -1], "o", color=INK)
ax.text(1.2, 1.08, "$(1,1)$", ha="left", va="center")
ax.text(-1.2, -1.08, "$(-1,-1)$", ha="right", va="center")
ax.text(2.0, 0.62, "$xy=1$", color=RED, ha="left", va="bottom")
ax.text(-1.15, 1.15, "$x^2+y^2=2$", color=BLUE, ha="right", va="bottom")
ax.text(2.15, 1.9, "$x=y$", ha="left", va="center")
ax.axhline(0, color=INK, lw=0.6)
ax.axvline(0, color=INK, lw=0.6)
ax.set(xlim=(-2.8, 2.8), ylim=(-2.6, 2.6), xlabel="$x$", ylabel="$y$")
ax.set_aspect("equal")
save(fig)
