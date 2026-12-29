import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

t = np.linspace(0, 2 * np.pi, 121)
fig, (a, b) = plt.subplots(1, 2, figsize=(7, 3.6))
a.fill([1, 0, -1, 0], [0, 1, 0, -1], color=BLUE, alpha=0.25)
b.fill(np.cos(t), np.sin(t), color=BLUE, alpha=0.25)
y = np.array([-1.3, 1.3])
for k, ax in ((0, a), (-1, a), (1, a), (0.5, a), (0, b)):
    ax.plot(1 - k * y, y, color=RED, lw=1.4)
for k, ha in ((-1, "left"), (0, "center"), (1, "right"), (0.5, "center")):
    a.text(1 - k * 1.3, 1.38, f"${k}$", color=RED, ha=ha)
b.text(1, 1.38, "$a=0$", color=RED, ha="center")
for ax, s in ((a, r"$\|\cdot\|_1$"), (b, r"$\|\cdot\|_2$")):
    ax.plot([1], [0], "o", color=INK, ms=5)
    ax.text(0, 0, s, ha="center", va="center")
    ax.set_xlim(-1.2, 2.5)
    ax.set_ylim(-1.4, 1.6)
    bare(ax)
save(fig)
