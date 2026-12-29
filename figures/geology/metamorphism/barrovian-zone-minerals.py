"""Range of index and accompanying minerals in metamorphosed mudrock, zone by zone."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

zones = ["chlorite", "biotite", "garnet", "staurolite", "kyanite", "sillimanite"]
bars = [("chlorite", 0, 2), ("biotite", 1, 6), ("garnet", 2, 6), ("staurolite", 3, 4), ("kyanite", 4, 5), ("sillimanite", 5, 6),
        ("quartz, muscovite", 0, 6)]
fig, ax = plt.subplots(figsize=(8, 3.6))
for i, (n, s, e) in enumerate(bars):
    col = BLUE if i < 6 else INK
    ax.plot([s + 0.03, e - 0.03], [-i, -i], color=col, lw=7, solid_capstyle="butt", alpha=0.8 if i < 6 else 0.45)
    ax.text(-0.12, -i, n, ha="right", va="center")
ax.plot([4.03, 4.97], [-3, -3], color=BLUE, lw=3, ls=(0, (1.6, 1.2)))
for j in range(1, 6):
    ax.plot([j, j], [-6.5, 0.5], color=RED, lw=1, ls="--")
for j, z in enumerate(zones):
    ax.text(j + 0.5, 0.75, z + "\nzone", ha="center", va="bottom")
ax.text(5.0, -7.0, "isograds (dashed)", color=RED, ha="center")
arrow(ax, (0.1, -7.0), (3.4, 0))
ax.text(0.1, -7.75, "increasing grade", va="center")
ax.set(xlim=(-1.6, 6.05), ylim=(-8, 2))
ax.axis("off")
fig.tight_layout()
save(fig)
