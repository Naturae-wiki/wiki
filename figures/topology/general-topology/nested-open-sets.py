import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.4, 3.2))
t = np.linspace(0, 2 * np.pi, 121)
for k, name in ((3, "$U_{3/4}$"), (2, "$U_{1/2}$"), (1, "$U_{1/4}$")):
    a, b = 0.8 + 0.75 * k, 0.5 + 0.42 * k
    ax.fill(a * np.cos(t), b * np.sin(t), color=BLUE, alpha=0.13, lw=0)
    ax.plot(a * np.cos(t), b * np.sin(t), color=BLUE, lw=1.3, ls="--")
    ax.text(a - 0.38, 0, name, color=BLUE, ha="center", va="center", fontsize=9)
ax.fill(0.75 * np.cos(t), 0.5 * np.sin(t), color=RED, alpha=0.6, lw=0)
ax.text(0, 0, "$A$", ha="center", va="center")
ax.fill(4.4 + 0.6 * np.cos(t), 1.2 * np.sin(t), color=OCHRE, alpha=0.6, lw=0)
ax.text(4.4, 0, "$B$", ha="center", va="center")
ax.text(0, 2.1, "$f=0$ on $A$", color=RED, ha="center", va="center")
ax.text(4.4, 2.1, "$f=1$ on $B$", color=OCHRE, ha="center", va="center")
bare(ax)
save(fig)
