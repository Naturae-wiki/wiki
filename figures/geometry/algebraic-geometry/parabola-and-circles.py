import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5.0, 4.6))
x = np.linspace(-1.6, 1.6, 101)
ax.plot(x, x**2, color=RED)
a = np.linspace(0, 2 * np.pi, 121)
ax.plot(np.cos(a), 1 + np.sin(a), color=BLUE)
ax.plot(0.5 * np.cos(a), 0.5 + 0.5 * np.sin(a), color=GREEN)
ax.plot([0, 1, -1], [0, 1, 1], "o", color=INK)
ax.text(1.12, 0.95, "1", ha="left", va="center")
ax.text(-1.12, 0.95, "1", ha="right", va="center")
ax.text(0.0, -0.12, "2 (large circle), 4 (small circle)", ha="center", va="top")
ax.text(1.55, 2.1, "$y=x^2$", color=RED, ha="left")
ax.text(0, 2.06, "$x^2+y^2=2y$", color=BLUE, ha="center", va="bottom")
ax.text(0, 1.05, "$x^2+y^2=y$", color=GREEN, ha="center", va="bottom")
ax.set(xlim=(-2.1, 2.1), ylim=(-0.45, 2.6))
bare(ax)
save(fig)
