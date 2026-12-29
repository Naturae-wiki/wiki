import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(9, 2.2))
x = 2.4 * (1 - 0.75 ** np.arange(14))
ax.scatter(x, 0 * x, s=16, color=INK, zorder=2)
ax.text(1.2, -0.75, r"$0,1,2,\dots$", ha="center", fontsize=12)
ax.text(1.2, 0.55, "standard", ha="center", fontsize=11)
# each block is a copy of the integers, squeezed into a bounded interval
k = np.arange(-9, 10)
offset = np.sign(k) * 0.75 * (1 - 0.72 ** np.abs(k))
for centre, name in [(4.3, "$d$"), (6.8, "$c$"), (9.3, "$c+d$"), (11.8, "$c+c$")]:
    ax.scatter(centre + offset, 0 * offset, s=12, color=BLUE, zorder=2)
    ax.scatter([centre], [0], s=55, color=RED, zorder=3)
    ax.text(centre, -0.75, name, color=RED, ha="center", fontsize=12)
for u in (3.0, 5.55, 8.05, 10.55, 13.1):
    ax.text(u, 0, r"$\cdots$", ha="center", va="center", fontsize=12)
ax.text(8.05, 0.55, "nonstandard blocks", color=BLUE, ha="center", fontsize=11)
ax.set_xlim(-0.3, 13.5)
ax.set_ylim(-1.1, 1)
ax.axis("off")
save(fig)
