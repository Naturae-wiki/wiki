import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(8, 3.4))
rows = [(3, [2]), (2, [2, 5]), (1, [2, 5, 9])]
for y, demands in rows:
    n = np.arange(13)
    c = max(demands) + 1
    ax.plot([0, 12.6], [y, y], color=INK, lw=0.8)
    ax.scatter(n, 0 * n + y, s=16, color=INK, zorder=2)
    ax.scatter([c], [y], s=70, color=RED, zorder=3)
    ax.text(c, y + 0.3, f"$c={c}$", color=RED, ha="center", fontsize=11)
    ax.text(-0.5, y, "$c>" + ",".join(map(str, demands)) + "$", ha="right", va="center", fontsize=11)
# all demands: standard part, then elements around c (a schematic part of the model)
x = 7 * (1 - 0.8 ** np.arange(18))
ax.scatter(x, 0 * x, s=14, color=INK, zorder=2)
ax.text(3.5, -0.5, r"$0,1,2,\dots$", ha="center", fontsize=11)
z = np.arange(-2, 3)
ax.scatter(10.3 + z, 0 * z, s=16, color=BLUE, zorder=2)
ax.scatter([10.3], [0], s=70, color=RED, zorder=3)
ax.text(10.3, 0.3, "$c$", color=RED, ha="center", fontsize=11)
ax.text(9.3, -0.5, "$c-1$", color=BLUE, ha="center", fontsize=11)
ax.text(11.3, -0.5, "$c+1$", color=BLUE, ha="center", fontsize=11)
for u in (7.8, 12.8):
    ax.text(u, 0, r"$\cdots$", color=BLUE, ha="center", va="center", fontsize=12)
ax.text(-0.5, 0, "all $n<c$", ha="right", va="center", fontsize=11)
ax.set_xlim(-2.6, 13.3)
ax.set_ylim(-0.8, 3.6)
ax.axis("off")
save(fig)
