import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

V = np.array([[0, 0], [4, 0], [0, 2]], float)
p = np.array([4.0, 3.0])
n = np.array([1.0, 2.0])
q = p - (p @ n - 4) / (n @ n) * n

fig, ax = plt.subplots(figsize=(5.6, 4))
ax.fill(*V.T, facecolor=BLUE, alpha=0.18)
ax.plot(*np.vstack([V, V[:1]]).T, color=BLUE, lw=1.8)
x = np.array([0.6, 5.6])
ax.plot(x, (7 - x) / 2, color=GREEN, ls="--", lw=1.6)
arrow(ax, q, p - q, color=RED)
ax.plot(*p, "o", color=INK)
ax.plot(*q, "o", color=INK)
ax.text(1.0, 0.6, "$C$", fontsize=15, color=BLUE)
ax.text(4.12, 3.05, "$p=(4,3)$")
ax.text(2.55, 0.25, "$q$", ha="center")
ax.text(3.2, 0.95, "$n$", color=RED)
ax.text(0.75, 3.3, "$x+2y=7$", color=GREEN)
ax.text(-0.1, -0.3, "$(0,0)$", ha="center")
ax.text(4, -0.3, "$(4,0)$", ha="center")
ax.text(-0.1, 2.12, "$(0,2)$", ha="center")
ax.set_xlim(-0.6, 5.9)
ax.set_ylim(-0.5, 3.7)
bare(ax)
save(fig)
