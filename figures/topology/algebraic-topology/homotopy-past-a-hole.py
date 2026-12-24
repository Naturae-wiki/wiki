import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(5, 4))
t = np.linspace(0, 2 * np.pi, 121)
for s in (0, 0.25, 0.5, 0.75, 1):
    c, r = 1 - s, 3 - 2 * s
    col = RED if s == 0 else BLUE if s == 1 else INK
    ax.plot(c + r * np.cos(t), r * np.sin(t), color=col, lw=2 if s in (0, 1) else 0.9)
ax.plot([0], [0], "x", color=INK, ms=9, mew=2)
ax.text(0.15, -0.12, "$0$", va="top")
ax.text(1, 3.12, "$s=0$", color=RED, ha="center", va="bottom")
ax.text(0, 0.88, "$s=1$", color=BLUE, ha="center", va="top")
ax.set_ylim(-3.2, 3.6)
bare(ax)
save(fig)
