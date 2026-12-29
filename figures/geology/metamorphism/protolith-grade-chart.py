"""Chart: protolith and grade against rock name, with a contact-metamorphism column."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(8.4, 4.6))
rows = [("mudstone", ["slate", "phyllite", "schist", "gneiss"], "hornfels", BLUE),
        ("basalt", ["greenschist", None, "amphibolite", "granulite"], "hornfels", GREEN),
        ("sandstone\n(quartz-rich)", ["quartzite", None, None, None], "quartzite", OCHRE),
        ("limestone", ["marble", None, None, None], "marble", RED)]
for i, (p, names, c, col) in enumerate(rows):
    y = -i
    ax.text(-0.15, y, p, ha="right", va="center")
    j = 0
    while j < 4:
        w = 1
        while j + w < 4 and names[j + w] is None:
            w += 1
        ax.add_patch(plt.Rectangle((j + 0.04, y - 0.33), w - 0.08, 0.66, fc=col, alpha=0.2, ec="none"))
        ax.add_patch(plt.Rectangle((j + 0.04, y - 0.33), w - 0.08, 0.66, fc="none", ec=col, lw=1.3))
        ax.text(j + w / 2, y, names[j], ha="center", va="center")
        j += w
    ax.add_patch(plt.Rectangle((4.34, y - 0.33), 1.0, 0.66, fc="none", ec=col, lw=1.3, ls="--"))
    ax.text(4.84, y, c, ha="center", va="center")
for j, t in enumerate(["very low", "low", "medium", "high"]):
    ax.text(j + 0.5, 0.5, t, ha="center")
ax.text(2, 1.12, "regional metamorphism: grade", ha="center")
arrow(ax, (0.1, 0.95), (3.8, 0))
ax.text(4.84, 0.5, "contact", ha="center")
ax.text(-0.15, 0.5, "protolith", ha="right")
ax.set(xlim=(-1.15, 5.4), ylim=(-3.45, 1.4))
ax.axis("off")
fig.tight_layout()
save(fig)
